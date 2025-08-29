// src/App.jsx
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import HomePage from './components/HomePage';
import ChallengeListPage from './components/ChallengeListPage';
import './App.css'; // Keep this for any global styles

function App() {
  return (
    <BrowserRouter>
      <Navbar />
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/challenges" element={<ChallengeListPage />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;