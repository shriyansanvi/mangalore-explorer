// src/components/ChallengeListPage.jsx

import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';

function ChallengeListPage() {
  const [challenges, setChallenges] = useState([]);

  // This part stays the same - we still need to fetch the data
  useEffect(() => {
    const apiUrl = 'http://127.0.0.1:8000/api/challenges/';
    fetch(apiUrl)
      .then(response => response.json())
      .then(data => setChallenges(data.features))
      .catch(error => console.error("Error fetching challenges:", error));
  }, []);

  // This part changes - we display a list instead of a map
  return (
    <div style={{ padding: '2rem' }}>
      <h1>Available Challenges</h1>
      <ul style={{ listStyle: 'none', padding: 0 }}>
        {challenges.map(challenge => (
          <li key={challenge.id} style={{ marginBottom: '1.5rem', fontSize: '1.2rem' }}>
            <Link to={`/challenges/${challenge.id}`}>
              {challenge.properties.title}
            </Link>
            <p style={{ fontSize: '1rem', margin: 0, color: '#555' }}>
              {challenge.properties.points} Points
            </p>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default ChallengeListPage;