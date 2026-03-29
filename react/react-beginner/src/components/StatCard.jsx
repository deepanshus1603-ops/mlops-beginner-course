function StatCard({ icon, title, value }) {
  return (
    <div className="stat-card">
      <div className="card-icon">{icon}</div>
      <div>
        <h3>{title}</h3>
        <p>{value}</p>
      </div>
    </div>
  )
}

export default StatCard