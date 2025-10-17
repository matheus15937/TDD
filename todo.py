from dataclasses import dataclass, field
from typing import Dict, Optional
import itertools

@dataclass
class Task:
    id: int
    name: str
    description: str
    status: str = field(default="pending")  

class TodoList:
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._id_counter = itertools.count(1)
    
    def add_task(self, name: str, description: str) -> Task:
        if not name or not name.strip():
            raise ValueError("O nome da tarefa é obrigatório.")
        tid = next(self._id_counter)
        task = Task(id=tid, name=name.strip(), description=(description or "").strip())
        self._tasks[tid] = task
        return task
    
    def get_task(self, task_id: int) -> Task:
        try:
            return self._tasks[task_id]
        except KeyError:
            raise KeyError(f"Tarefa com id {task_id} não encontrada.")
    
    def mark_completed(self, task_id: int) -> Task:
        task = self.get_task(task_id)
        if task.status == "completed":
            return task  
        task.status = "completed"
        return task
    
    def mark_in_progress(self, task_id: int) -> Task:
        task = self.get_task(task_id)
        if task.status == "completed":
            raise ValueError("Não é possível marcar como 'em andamento' uma tarefa já concluída.")
        task.status = "in_progress"
        return task
    
    def edit_task(self, task_id: int, new_name: Optional[str], new_description: Optional[str]) -> Task:
        task = self.get_task(task_id)
        if new_name is not None:
            if not new_name.strip():
                raise ValueError("O nome da tarefa não pode ser vazio.")
            task.name = new_name.strip()
        if new_description is not None:
            task.description = new_description.strip()
        return task
    
    def delete_task(self, task_id: int) -> None:
        if task_id not in self._tasks:
            raise KeyError(f"Tarefa com id {task_id} não encontrada.")
        del self._tasks[task_id]
    
    def list_tasks(self):
        return list(self._tasks.values())