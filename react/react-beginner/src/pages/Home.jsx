import { useMemo } from 'react'
import StatCard from '../components/StatCard'
import SectionCard from '../components/SectionCard'

function Home() {
  const notes = useMemo(() => {
    const savedNotes = localStorage.getItem('dashboard-notes')
    return savedNotes ? JSON.parse(savedNotes) : []
  }, [])

  const transactions = useMemo(() => {
    const savedTransactions = localStorage.getItem('dashboard-expenses')
    return savedTransactions ? JSON.parse(savedTransactions) : []
  }, [])

  const income = transactions
    .filter(item => item.type === 'income')
    .reduce((sum, item) => sum + item.amount, 0)

  const expense = transactions
    .filter(item => item.type === 'expense')
    .reduce((sum, item) => sum + item.amount, 0)

  const balance = income - expense

  const recentNotes = [...notes].slice(-3).reverse()
  const recentTransactions = [...transactions].slice(-3).reverse()

  return (
    <div className="page-card">
      <h2>Home</h2>
      <p className="page-subtitle">Overview of your notes and expenses.</p>

      <div className="stats-grid">
        <StatCard icon="📝" title="Total Notes" value={notes.length} />
        <StatCard icon="⬆️" title="Income" value={`Rs ${income}`} />
        <StatCard icon="⬇️" title="Expense" value={`Rs ${expense}`} />
        <StatCard icon="💰" title="Balance" value={`Rs ${balance}`} />
      </div>

      <div className="dashboard-sections">
        <SectionCard title="Recent Notes">
          {recentNotes.length === 0 ? (
            <p className="muted-text">No notes yet.</p>
          ) : (
            <ul className="simple-list">
              {recentNotes.map(note => (
                <li key={note.id} className="simple-list-item">
                  <span className="list-icon">📝</span>
                  <span>{note.text}</span>
                </li>
              ))}
            </ul>
          )}
        </SectionCard>

        <SectionCard title="Recent Transactions">
          {recentTransactions.length === 0 ? (
            <p className="muted-text">No transactions yet.</p>
          ) : (
            <ul className="simple-list">
              {recentTransactions.map(item => (
                <li key={item.id} className="simple-list-item">
                  <span className="list-icon">
                    {item.type === 'income' ? '⬆️' : '⬇️'}
                  </span>
                  <span>
                    {item.title} - Rs {item.amount}
                  </span>
                </li>
              ))}
            </ul>
          )}
        </SectionCard>
      </div>
    </div>
  )
}

export default Home