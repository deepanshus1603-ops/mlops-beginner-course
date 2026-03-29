import { useEffect, useMemo, useState } from 'react'
import SectionCard from '../components/SectionCard'
import ConfirmModal from '../components/ConfirmModal'

function Notes() {
  const [note, setNote] = useState('')
  const [searchTerm, setSearchTerm] = useState('')
  const [notes, setNotes] = useState(() => {
    const savedNotes = localStorage.getItem('dashboard-notes')
    return savedNotes ? JSON.parse(savedNotes) : []
  })

  const [showDeleteModal, setShowDeleteModal] = useState(false)
  const [noteToDelete, setNoteToDelete] = useState(null)
  const [showClearModal, setShowClearModal] = useState(false)

  function handleAddNote() {
    if (note.trim() === '') return

    const newNote = {
      id: Date.now(),
      text: note.trim(),
    }

    setNotes(prevNotes => [...prevNotes, newNote])
    setNote('')
  }

  function openDeleteModal(id) {
    setNoteToDelete(id)
    setShowDeleteModal(true)
  }

  function confirmDeleteNote() {
    setNotes(prevNotes => prevNotes.filter(item => item.id !== noteToDelete))
    setShowDeleteModal(false)
    setNoteToDelete(null)
  }

  function cancelDeleteNote() {
    setShowDeleteModal(false)
    setNoteToDelete(null)
  }

  function confirmClearAllNotes() {
    setNotes([])
    setShowClearModal(false)
  }

  const filteredNotes = useMemo(() => {
    return notes.filter(item =>
      item.text.toLowerCase().includes(searchTerm.toLowerCase())
    )
  }, [notes, searchTerm])

  useEffect(() => {
    localStorage.setItem('dashboard-notes', JSON.stringify(notes))
  }, [notes])

  return (
    <div className="page-card">
      <h2>Notes</h2>
      <p className="page-subtitle">Capture quick thoughts and reminders.</p>

      <SectionCard title="Add Note">
        <div className="toolbar">
          <input
            type="text"
            placeholder="Write a note"
            value={note}
            onChange={e => setNote(e.target.value)}
          />
          <button onClick={handleAddNote}>Add Note</button>
        </div>
      </SectionCard>

      <SectionCard title="Search Notes">
        <div className="toolbar">
          <input
            type="text"
            placeholder="Search notes"
            value={searchTerm}
            onChange={e => setSearchTerm(e.target.value)}
          />
        </div>
      </SectionCard>

      <SectionCard title="All Notes">
        <div className="section-topbar">
          <p>Total Notes: {notes.length}</p>
          <button
            onClick={() => setShowClearModal(true)}
            disabled={notes.length === 0}
          >
            Clear All
          </button>
        </div>

        {filteredNotes.length === 0 ? (
          <p className="empty-message">No notes found.</p>
        ) : (
          <ul className="list">
            {filteredNotes.map(item => (
              <li key={item.id} className="list-item">
                <span>{item.text}</span>
                <button onClick={() => openDeleteModal(item.id)}>Delete</button>
              </li>
            ))}
          </ul>
        )}
      </SectionCard>

      <ConfirmModal
        isOpen={showDeleteModal}
        title="Delete Note"
        message="Are you sure you want to delete this note?"
        onConfirm={confirmDeleteNote}
        onCancel={cancelDeleteNote}
      />

      <ConfirmModal
        isOpen={showClearModal}
        title="Clear All Notes"
        message="Are you sure you want to remove all notes?"
        onConfirm={confirmClearAllNotes}
        onCancel={() => setShowClearModal(false)}
      />
    </div>
  )
}

export default Notes