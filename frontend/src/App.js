import './App.css';
import axios from 'axios';
import { useState, useEffect } from 'react';

function App() {
  const [data, setData] = useState([]);

  useEffect(() => {
    const path = window.location.pathname;
    
    axios.get(`http://backend:8000${path}`)
      .then(res => {
        setData(res.data);
      })
  }, []);

  return (
    <div>
      {data.map(p => <p key={p.id}>{p.id} {p.name} {p.age}</p>)}
    </div>
  );
}

export default App;
