import { useState } from 'react'
import ProjectOne from './projects/ProjectOne'
import ProjectTwo from './projects/ProjectTwo'
import ProjectThree from './projects/ProjectThree'
import './index.css'

function App() {
  const [activeTab, setActiveTab] = useState('project1')

  return (
    <div className="app-container">
      <h1 className="main-heading">React Practice Projects</h1>

      <div className="tabs">
        <button
          className={activeTab === 'project1' ? 'tab active-tab' : 'tab'}
          onClick={() => setActiveTab('project1')}
        >
          Project 1
        </button>

        <button
          className={activeTab === 'project2' ? 'tab active-tab' : 'tab'}
          onClick={() => setActiveTab('project2')}
        >
          Project 2
        </button>

        <button
          className={activeTab === 'project3' ? 'tab active-tab' : 'tab'}
          onClick={() => setActiveTab('project3')}
        >
          Project 3
        </button>
      </div>

      <div className="tab-content">
        {activeTab === 'project1' && <ProjectOne />}
        {activeTab === 'project2' && <ProjectTwo />}
        {activeTab === 'project3' && <ProjectThree />}
      </div>
    </div>
  )
}

export default App