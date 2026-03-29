import { useEffect, useMemo, useState } from 'react'
import SectionCard from '../components/SectionCard'
import StatCard from '../components/StatCard'
import ConfirmModal from '../components/ConfirmModal'

function Expenses() {
  const [title, setTitle] = useState('')
  const [amount, setAmount] = useState('')
  const [type, setType] = useState('expense')
  const [transactions, setTransactions] = useState(() => {
    const savedTransactions = localStorage.getItem('dashboard-expenses')
    return savedTransactions ? JSON.parse(savedTransactions) : []
  })

  const [showDeleteModal, setShowDeleteModal] = useState(false)
  const [transactionToDelete, setTransactionToDelete] = useState(null)
  const [showClearModal, setShowClearModal] = useState(false)

  function handleAddTransaction() {
    if (title.trim() === '' || amount.trim() === '') return

    const newTransaction = {
      id: Date.now(),
      title: title.trim(),
      amount: Number(amount),
      type,
    }

    setTransactions(prev => [...prev, newTransaction])
    setTitle('')
    setAmount('')
    setType('expense')
  }

  function openDeleteModal(id) {
    setTransactionToDelete(id)
    setShowDeleteModal(true)
  }

  function confirmDeleteTransaction() {
    setTransactions(prev => prev.filter(item => item.id !== transactionToDelete))
    setShowDeleteModal(false)
    setTransactionToDelete(null)
  }

  function cancelDeleteTransaction() {
    setShowDeleteModal(false)
    setTransactionToDelete(null)
  }

  function confirmClearAllTransactions() {
    setTransactions([])
    setShowClearModal(false)
  }

  const income = useMemo(() => {
    return transactions
      .filter(item => item.type === 'income')
      .reduce((sum, item) => sum + item.amount, 0)
  }, [transactions])

  const expense = useMemo(() => {
    return transactions
      .filter(item => item.type === 'expense')
      .reduce((sum, item) => sum + item.amount, 0)
  }, [transactions])

  const balance = income - expense

  useEffect(() => {
    localStorage.setItem('dashboard-expenses', JSON.stringify(transactions))
  }, [transactions])

  return (
    <div className="page-card">
      <h2>Expenses</h2>
      <p className="page-subtitle">Track your money flow clearly.</p>

      <div className="stats-grid three-cols">
        <StatCard icon="⬆️" title="Income" value={`Rs ${income}`} />
        <StatCard icon="⬇️" title="Expense" value={`Rs ${expense}`} />
        <StatCard icon="💰" title="Balance" value={`Rs ${balance}`} />
      </div>

      <SectionCard title="Add Transaction">
        <div className="toolbar toolbar-grid">
          <input
            type="text"
            placeholder="Title"
            value={title}
            onChange={e => setTitle(e.target.value)}
          />

          <input
            type="number"
            placeholder="Amount"
            value={amount}
            onChange={e => setAmount(e.target.value)}
          />

          <select value={type} onChange={e => setType(e.target.value)}>
            <option value="expense">Expense</option>
            <option value="income">Income</option>
          </select>

          <button onClick={handleAddTransaction}>Add</button>
        </div>
      </SectionCard>

      <SectionCard title="Transactions">
        <div className="section-topbar">
          <p>Total Transactions: {transactions.length}</p>
          <button
            onClick={() => setShowClearModal(true)}
            disabled={transactions.length === 0}
          >
            Clear All
          </button>
        </div>

        {transactions.length === 0 ? (
          <p className="empty-message">No transactions found.</p>
        ) : (
          <ul className="list">
            {transactions.map(item => (
              <li key={item.id} className="list-item">
                <span>
                  {item.type === 'income' ? '⬆️' : '⬇️'} {item.title} - Rs {item.amount}
                </span>
                <button onClick={() => openDeleteModal(item.id)}>Delete</button>
              </li>
            ))}
          </ul>
        )}
      </SectionCard>

      <ConfirmModal
        isOpen={showDeleteModal}
        title="Delete Transaction"
        message="Are you sure you want to delete this transaction?"
        onConfirm={confirmDeleteTransaction}
        onCancel={cancelDeleteTransaction}
      />

      <ConfirmModal
        isOpen={showClearModal}
        title="Clear All Transactions"
        message="Are you sure you want to remove all transactions?"
        onConfirm={confirmClearAllTransactions}
        onCancel={() => setShowClearModal(false)}
      />
    </div>
  )
}

export default Expenses