#!/usr/bin/env python3
"""ComfyUI Bridge — envoie un prompt à un workflow ComfyUI et récupère le résultat."""

import argparse
import json
import os
import random
import sys
import time
import urllib.request
import urllib.error
import uuid

COMFYUI_URL = os.environ.get("COMFYUI_URL", "http://127.0.0.1:8188")
WORKFLOWS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "workflows")
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
POLL_INTERVAL = 1.0


def list_workflows():
    """Liste les workflows disponibles dans le dossier workflows/."""
    if not os.path.isdir(WORKFLOWS_DIR):
        return []
    return [
        f.removesuffix(".json")
        for f in sorted(os.listdir(WORKFLOWS_DIR))
        if f.endswith(".json") and not f.startswith("_")
    ]


def load_workflow(name: str) -> dict:
    """Charge un workflow JSON et son fichier de config associé s'il existe."""
    path = os.path.join(WORKFLOWS_DIR, f"{name}.json")
    if not os.path.isfile(path):
        print(f"Erreur : workflow '{name}' introuvable dans {WORKFLOWS_DIR}/", file=sys.stderr)
        print(f"Workflows disponibles : {', '.join(list_workflows()) or '(aucun)'}", file=sys.stderr)
        sys.exit(1)
    with open(path) as f:
        workflow = json.load(f)
    return workflow


def load_workflow_config(name: str) -> dict:
    """Charge la config d'un workflow (mapping des paramètres vers les nœuds)."""
    path = os.path.join(WORKFLOWS_DIR, f"_{name}.config.json")
    if os.path.isfile(path):
        with open(path) as f:
            return json.load(f)
    return auto_detect_config(load_workflow(name))


def auto_detect_config(workflow: dict) -> dict:
    """Détecte automatiquement les nœuds de prompt dans un workflow."""
    config = {}
    for node_id, node in workflow.items():
        class_type = node.get("class_type", "")
        inputs = node.get("inputs", {})
        if "text" in inputs and "clip" in class_type.lower():
            config.setdefault("prompt_nodes", []).append({"node_id": node_id, "field": "text"})
        elif "text" in inputs and "prompt" in class_type.lower():
            config.setdefault("prompt_nodes", []).append({"node_id": node_id, "field": "text"})
        elif "prompt" in inputs:
            config.setdefault("prompt_nodes", []).append({"node_id": node_id, "field": "prompt"})
    return config


def inject_prompt(workflow: dict, config: dict, prompt: str, negative: str = "") -> dict:
    """Injecte le prompt (et le négatif) dans le workflow."""
    prompt_nodes = config.get("prompt_nodes", [])
    if not prompt_nodes:
        print("Attention : aucun nœud de prompt détecté. Le workflow sera envoyé tel quel.", file=sys.stderr)
        return workflow

    for entry in prompt_nodes:
        node_id = str(entry["node_id"])
        field = entry.get("field", "text")
        role = entry.get("role", "positive")
        if node_id in workflow:
            if role == "negative" and negative:
                workflow[node_id]["inputs"][field] = negative
            elif role != "negative":
                workflow[node_id]["inputs"][field] = prompt
    return workflow


def inject_params(workflow: dict, config: dict, params: dict) -> dict:
    """Injecte des paramètres supplémentaires (seed, steps, resolution, etc.)."""
    param_map = config.get("params", {})
    for param_name, value in params.items():
        if param_name in param_map:
            mapping = param_map[param_name]
            targets = mapping if isinstance(mapping, list) else [mapping]
            for target in targets:
                node_id = str(target["node_id"])
                field = target["field"]
                if node_id in workflow:
                    workflow[node_id]["inputs"][field] = value
    return workflow


def queue_prompt(workflow: dict, client_id: str) -> str:
    """Envoie le workflow à ComfyUI et retourne le prompt_id."""
    payload = json.dumps({"prompt": workflow, "client_id": client_id}).encode()
    req = urllib.request.Request(
        f"{COMFYUI_URL}/prompt",
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req) as resp:
            result = json.loads(resp.read())
            return result["prompt_id"]
    except urllib.error.URLError as e:
        print(f"Erreur de connexion à ComfyUI ({COMFYUI_URL}) : {e}", file=sys.stderr)
        sys.exit(1)


def wait_for_completion(prompt_id: str) -> dict:
    """Attend la fin de l'exécution et retourne l'historique."""
    while True:
        try:
            with urllib.request.urlopen(f"{COMFYUI_URL}/history/{prompt_id}") as resp:
                history = json.loads(resp.read())
                if prompt_id in history:
                    return history[prompt_id]
        except urllib.error.URLError:
            pass
        time.sleep(POLL_INTERVAL)


COMFYUI_OUTPUT_DIR = os.environ.get("COMFYUI_OUTPUT_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comfyui", "output"))


def download_outputs(history: dict, output_dir: str) -> list[str]:
    """Télécharge les fichiers générés, supprime le doublon côté ComfyUI, et retourne les chemins locaux."""
    os.makedirs(output_dir, exist_ok=True)
    downloaded = []
    outputs = history.get("outputs", {})
    for node_id, node_output in outputs.items():
        for output_type in ("images", "audio", "video", "gifs", "files"):
            for item in node_output.get(output_type, []):
                filename = item.get("filename", "")
                subfolder = item.get("subfolder", "")
                file_type = item.get("type", "output")
                if not filename:
                    continue
                local_path = os.path.join(output_dir, filename)
                comfyui_file = os.path.join(COMFYUI_OUTPUT_DIR, subfolder, filename)
                try:
                    url = f"{COMFYUI_URL}/view?filename={filename}&subfolder={subfolder}&type={file_type}"
                    urllib.request.urlretrieve(url, local_path)
                except Exception:
                    if os.path.isfile(comfyui_file):
                        import shutil
                        shutil.copy2(comfyui_file, local_path)
                    else:
                        print(f"WARN: fichier introuvable: {filename}", file=sys.stderr)
                        continue
                downloaded.append(local_path)
                if os.path.isfile(comfyui_file):
                    os.remove(comfyui_file)
    return downloaded


def free_vram():
    """Décharge les modèles et libère la VRAM sur ComfyUI."""
    payload = json.dumps({"unload_models": True, "free_memory": True}).encode()
    req = urllib.request.Request(
        f"{COMFYUI_URL}/free",
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req) as resp:
            resp.read()
        print("VRAM libérée (modèles déchargés)")
    except Exception as e:
        print(f"Erreur libération VRAM: {e}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description="ComfyUI Bridge — génération via workflow")
    parser.add_argument("--workflow", "-w", required=True, help="Nom du workflow (sans .json)")
    parser.add_argument("--prompt", "-p", required=True, help="Prompt de génération")
    parser.add_argument("--negative", "-n", default="", help="Prompt négatif")
    parser.add_argument("--output-dir", "-o", default=OUTPUT_DIR, help="Dossier de sortie")
    parser.add_argument("--param", action="append", default=[], help="Paramètre supplémentaire (clé=valeur)")
    parser.add_argument("--list", action="store_true", help="Lister les workflows disponibles")
    parser.add_argument("--dry-run", action="store_true", help="Afficher le workflow modifié sans l'envoyer")
    parser.add_argument("--free-vram", action="store_true", help="Décharger les modèles et libérer la VRAM après génération")
    args = parser.parse_args()

    if args.list:
        workflows = list_workflows()
        if workflows:
            print("Workflows disponibles :")
            for w in workflows:
                print(f"  - {w}")
        else:
            print(f"Aucun workflow trouvé dans {WORKFLOWS_DIR}/")
        return

    params = {}
    for p in args.param:
        if "=" not in p:
            print(f"Erreur : paramètre invalide '{p}' (format attendu : clé=valeur)", file=sys.stderr)
            sys.exit(1)
        key, val = p.split("=", 1)
        try:
            val = json.loads(val)
        except json.JSONDecodeError:
            pass
        params[key] = val

    workflow = load_workflow(args.workflow)
    config = load_workflow_config(args.workflow)

    workflow = inject_prompt(workflow, config, args.prompt, args.negative)

    # Auto-randomise seed if config defines one but caller didn't pass it
    if "seed" not in params and "seed" in config.get("params", {}):
        params["seed"] = random.randint(0, 2**63 - 1)

    if params:
        workflow = inject_params(workflow, config, params)

    if args.dry_run:
        print(json.dumps(workflow, indent=2))
        return

    client_id = str(uuid.uuid4())
    print(f"Envoi du workflow '{args.workflow}' à ComfyUI...")
    prompt_id = queue_prompt(workflow, client_id)
    print(f"En attente (prompt_id: {prompt_id})...")

    history = wait_for_completion(prompt_id)

    status = history.get("status", {})
    if status.get("status_str") != "success":
        print(f"Erreur d'exécution ComfyUI : {status}", file=sys.stderr)
        sys.exit(1)

    workflow_category = args.workflow.split("-")[0] if "-" in args.workflow else args.workflow
    output_dir = os.path.join(args.output_dir, workflow_category)
    files = download_outputs(history, output_dir)
    if files:
        print(f"Fichiers générés ({len(files)}) :")
        for f in files:
            print(f"  {f}")
    else:
        print("Aucun fichier de sortie trouvé.")

    if args.free_vram:
        free_vram()


if __name__ == "__main__":
    main()
