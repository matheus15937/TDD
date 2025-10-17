import unittest
from todo import TodoList

class TestTodoListTDD(unittest.TestCase):
    def setUp(self):
        self.todo = TodoList()
    
    def test_add_task_success(self):
        t = self.todo.add_task("Comprar leite", "Ir ao mercado comprar 2L de leite")
        self.assertEqual(t.name, "Comprar leite")
        self.assertEqual(t.description, "Ir ao mercado comprar 2L de leite")
        self.assertEqual(t.status, "pending")
    
    def test_add_task_without_name_raises(self):
        with self.assertRaises(ValueError):
            self.todo.add_task("", "Descrição sem nome")
    
    def test_mark_completed_updates_status(self):
        t = self.todo.add_task("Tarefa", "Desc")
        self.todo.mark_completed(t.id)
        self.assertEqual(self.todo.get_task(t.id).status, "completed")
    
    def test_mark_completed_idempotent(self):
        t = self.todo.add_task("Tarefa", "Desc")
        self.todo.mark_completed(t.id)
        t2 = self.todo.mark_completed(t.id)
        self.assertEqual(t2.status, "completed")
    
    def test_mark_in_progress(self):
        t = self.todo.add_task("Tarefa", "Desc")
        self.todo.mark_in_progress(t.id)
        self.assertEqual(self.todo.get_task(t.id).status, "in_progress")
    
    def test_mark_in_progress_on_completed_raises(self):
        t = self.todo.add_task("Tarefa", "Desc")
        self.todo.mark_completed(t.id)
        with self.assertRaises(ValueError):
            self.todo.mark_in_progress(t.id)
    
    def test_edit_task_success(self):
        t = self.todo.add_task("Antigo", "Velha desc")
        self.todo.edit_task(t.id, new_name="Novo", new_description="Nova desc")
        t2 = self.todo.get_task(t.id)
        self.assertEqual(t2.name, "Novo")
        self.assertEqual(t2.description, "Nova desc")
    
    def test_edit_nonexistent_task_raises(self):
        with self.assertRaises(KeyError):
            self.todo.edit_task(999, new_name="X", new_description="Y")
    
    def test_delete_task_success(self):
        t = self.todo.add_task("Tarefa", "Desc")
        self.todo.delete_task(t.id)
        with self.assertRaises(KeyError):
            self.todo.get_task(t.id)
    
    def test_delete_nonexistent_task_raises(self):
        with self.assertRaises(KeyError):
            self.todo.delete_task(123456)

if __name__ == "__main__":
    unittest.main()