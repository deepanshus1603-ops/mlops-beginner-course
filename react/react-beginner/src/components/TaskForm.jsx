import { useState } from 'react'

function TaskForm({ onAddTask }) {
  const [input, setInput] = useState('')

  function handleSubmit(e) {
    e.preventDefault()

    if (input.trim() === '') return

    onAddTask(input.trim())
    setInput('')
  }

  return (
    <form className="task-form" onSubmit={handleSubmit}>
      <input
        type="text"
        placeholder="Enter a task"
        value={input}
        onChange={e => setInput(e.target.value)}
      />
      <button type="submit">Add Task</button>
    </form>
  )
}

export default TaskForm