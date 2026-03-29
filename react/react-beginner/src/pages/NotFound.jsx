import { Link } from 'react-router-dom'

function NotFound() {
  return (
    <div className="page-card">
      <h2>404 - Page Not Found</h2>
      <p className="page-subtitle">The page you are looking for does not exist.</p>
      <Link to="/" className="back-home-link">
        Go Back Home
      </Link>
    </div>
  )
}

export default NotFound