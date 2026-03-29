import { useEffect, useState } from 'react'
import TaskForm from '../components/TaskForm'
import TaskList from '../components/TaskList'

function ProjectTwo() {
  const [tasks, setTasks] = useState(() => {
    const savedTasks = localStorage.getItem('task-manager-tasks')
    return savedTasks ? JSON.parse(savedTasks) : []
  })

  function addTask(taskText) {
    const newTask = {
      id: Date.now(),
      text: taskText,
      completed: false,
    }

    setTasks(prevTasks => [...prevTasks, newTask])
  }

  function deleteTask(id) {
    setTasks(prevTasks => prevTasks.filter(task => task.id !== id))
  }

  function toggleTask(id) {
    setTasks(prevTasks =>
      prevTasks.map(task =>
        task.id === id ? { ...task, completed: !task.completed } : task
      )
    )
  }

  useEffect(() => {
    localStorage.setItem('task-manager-tasks', JSON.stringify(tasks))
  }, [tasks])

  return (
    <div className="project-card">
      <h2>Project 2 - Task Manager</h2>
      <TaskForm onAddTask={addTask} />
      <TaskList
        tasks={tasks}
        onDeleteTask={deleteTask}
        onToggleTask={toggleTask}
      />
    </div>
  )
}

export default ProjectTwo