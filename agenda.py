from __future__ import annotations

import json
from datetime import date, datetime
from pathlib import Path
from typing import Dict, List

DATA_FILE = Path(__file__).with_name("agenda_data.json")
REMINDER_FILE = Path(__file__).with_name("reminder_state.json")


def load_data() -> Dict[str, List[Dict[str, object]]]:
    if DATA_FILE.exists():
        with DATA_FILE.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    return {"tasks": []}


def save_data(data: Dict[str, List[Dict[str, object]]]) -> None:
    with DATA_FILE.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, ensure_ascii=False)


def load_reminder_state() -> Dict[str, object]:
    if REMINDER_FILE.exists():
        with REMINDER_FILE.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    return {"last_date": None}


def save_reminder_state(state: Dict[str, object]) -> None:
    with REMINDER_FILE.open("w", encoding="utf-8") as handle:
        json.dump(state, handle, indent=2, ensure_ascii=False)


def get_today() -> str:
    return date.today().isoformat()


def print_header(title: str) -> None:
    print("\n" + "═" * 60)
    print(f"{title}")
    print("═" * 60)


def show_tasks(data: Dict[str, List[Dict[str, object]]]) -> None:
    tasks = data.get("tasks", [])
    print_header("VISÃO GERAL DOS AFAZERES")

    if not tasks:
        print("Nenhum afazer cadastrado ainda. Que tal criar o primeiro?")
        return

    pending_tasks = [task for task in tasks if not task.get("completed", False)]
    completed_tasks = [task for task in tasks if task.get("completed", False)]

    if pending_tasks:
        print("📝 Pendentes")
        for task in pending_tasks:
            title = task.get("title", "Sem título")
            steps = task.get("steps", [])
            done_steps = sum(1 for step in steps if step.get("done", False))
            due_date = task.get("due_date") or "Sem prazo"
            print(f"- {title}")
            print(f"  Prazo: {due_date}")
            print(f"  Progresso: {done_steps}/{len(steps)} passos")

    if completed_tasks:
        print("\n✅ Concluídos")
        for task in completed_tasks:
            print(f"- {task.get('title', 'Sem título')}")


def add_task(data: Dict[str, List[Dict[str, object]]]) -> None:
    print_header("CRIAR NOVO AFAZER")
    title = input("Nome do afazer: ").strip()
    if not title:
        print("O nome não pode ficar vazio.")
        return

    description = input("Descrição (opcional): ").strip()
    due_date = input("Prazo (AAAA-MM-DD, opcional): ").strip()
    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("Formato de data inválido. Use AAAA-MM-DD.")
            return

    task = {
        "id": len(data.get("tasks", [])) + 1,
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
        "created_at": get_today(),
        "steps": [],
    }
    data.setdefault("tasks", []).append(task)
    save_data(data)
    print("✅ Afazer criado com sucesso!")


def add_step(data: Dict[str, List[Dict[str, object]]]) -> None:
    print_header("ADICIONAR PASSO")
    tasks = data.get("tasks", [])
    pending_tasks = [task for task in tasks if not task.get("completed", False)]
    if not pending_tasks:
        print("Não há afazeres pendentes para adicionar passos.")
        return

    print("Afazeres disponíveis:")
    for task in pending_tasks:
        print(f"{task['id']}. {task['title']}")

    choice = input("Digite o número do afazer: ").strip()
    task = next((item for item in pending_tasks if str(item["id"]) == choice), None)
    if not task:
        print("Afazer inválido. Tente novamente.")
        return

    title = input("Nome do novo passo: ").strip()
    if not title:
        print("O passo precisa de um nome.")
        return

    task.setdefault("steps", []).append({"id": len(task.get("steps", [])) + 1, "title": title, "done": False})
    save_data(data)
    print("✅ Passo adicionado com sucesso!")


def complete_step(data: Dict[str, List[Dict[str, object]]]) -> None:
    print_header("CONCLUIR PASSO")
    tasks = data.get("tasks", [])
    pending_tasks = [task for task in tasks if not task.get("completed", False)]
    if not pending_tasks:
        print("Não há afazeres pendentes no momento.")
        return

    print("Afazeres disponíveis:")
    for task in pending_tasks:
        print(f"{task['id']}. {task['title']}")

    task_choice = input("Digite o número do afazer: ").strip()
    task = next((item for item in pending_tasks if str(item["id"]) == task_choice), None)
    if not task:
        print("Afazer inválido. Tente novamente.")
        return

    steps = task.get("steps", [])
    if not steps:
        print("Este afazer ainda não possui passos.")
        return

    print("Passos do afazer:")
    for step in steps:
        state = "[x]" if step.get("done", False) else "[ ]"
        print(f"{step['id']}. {state} {step['title']}")

    step_choice = input("Digite o número do passo que deseja concluir: ").strip()
    step = next((item for item in steps if str(item["id"]) == step_choice), None)
    if not step:
        print("Passo inválido. Tente novamente.")
        return

    step["done"] = True
    if all(item.get("done", False) for item in steps):
        task["completed"] = True
        print("🎉 Todos os passos foram concluídos! Afazer marcado como concluído.")
    else:
        print("✅ Passo marcado como concluído.")

    save_data(data)


def complete_task(data: Dict[str, List[Dict[str, object]]]) -> None:
    print_header("CONCLUIR AFAZER")
    tasks = data.get("tasks", [])
    pending_tasks = [task for task in tasks if not task.get("completed", False)]
    if not pending_tasks:
        print("Você não tem afazeres pendentes.")
        return

    print("Afazeres disponíveis:")
    for task in pending_tasks:
        print(f"{task['id']}. {task['title']}")

    choice = input("Digite o número do afazer para concluir: ").strip()
    task = next((item for item in pending_tasks if str(item["id"]) == choice), None)
    if not task:
        print("Afazer inválido. Tente novamente.")
        return

    task["completed"] = True
    save_data(data)
    print("🎉 Afazer marcado como concluído com sucesso!")


def show_daily_reminder(data: Dict[str, List[Dict[str, object]]], reminder_state: Dict[str, object]) -> None:
    today = get_today()
    last_date = reminder_state.get("last_date")
    if last_date == today:
        return

    pending_tasks = [task for task in data.get("tasks", []) if not task.get("completed", False)]
    print_header(f"LEMBRETE DIÁRIO - {today}")
    if pending_tasks:
        print("Você ainda tem estes afazeres pendentes:")
        for task in pending_tasks:
            due_date = task.get("due_date") or "Sem prazo"
            print(f"- {task['title']} | Prazo: {due_date}")
    else:
        print("Nenhum afazer pendente hoje. Tudo em dia! 🌟")

    reminder_state["last_date"] = today
    save_reminder_state(reminder_state)


def main() -> None:
    data = load_data()
    reminder_state = load_reminder_state()

    print_header("SISTEMA DE AGENDA INTERATIVA")
    print("Bem-vindo! Organize seus afazeres de forma simples e prática.")
    show_daily_reminder(data, reminder_state)

    while True:
        print("\nMenu principal")
        print("1) ➕ Criar novo afazer")
        print("2) 🪜 Adicionar passo")
        print("3) ✔️  Concluir passo")
        print("4) ✅ Concluir afazer")
        print("5) 👀 Ver afazeres")
        print("0) 🚪 Sair")

        option = input("Escolha uma opção: ").strip()

        if option == "1":
            add_task(data)
        elif option == "2":
            add_step(data)
        elif option == "3":
            complete_step(data)
        elif option == "4":
            complete_task(data)
        elif option == "5":
            show_tasks(data)
        elif option == "0":
            print("Até logo! Seu planejamento está em ordem.")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
