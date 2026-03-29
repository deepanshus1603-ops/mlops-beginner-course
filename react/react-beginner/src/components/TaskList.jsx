function TaskList({ tasks, onDeleteTask, onToggleTask }) {
  if (tasks.length === 0) {
    return <p className="empty-message">No tasks yet.</p>
  }

  return (
    <ul className="task-list">
      {tasks.map(task => (
        <li key={task.id} className="task-item">
          <span
            className={task.completed ? 'completed' : ''}
            onClick={() => onToggleTask(task.id)}
          >
            {task.text}
          </span>

          <button onClick={() => onDeleteTask(task.id)}>Delete</button>
        </li>
      ))}
    </ul>
  )
}

export default TaskList