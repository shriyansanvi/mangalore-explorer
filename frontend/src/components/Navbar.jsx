// src/components/Navbar.jsx
import { Link } from 'react-router-dom';

// Simple CSS for styling, you can add this directly in the file
const navStyle = {
  backgroundColor: '#333',
  padding: '1rem',
  display: 'flex',
  gap: '1rem',
};

const linkStyle = {
  color: 'white',
  textDecoration: 'none',
  fontSize: '1.2rem',
};

function Navbar() {
  return (
    <nav style={navStyle}>
      <Link to="/" style={linkStyle}>Home</Link>
      <Link to="/challenges" style={linkStyle}>Challenges</Link>
    </nav>
  );
}

export default Navbar;