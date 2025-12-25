import React, { useState, useEffect } from 'react';
import { chiki_token_lagao, board_er_list_nao, board_details_nao } from './ChikiApi';
import './App.css';

// // todo: shob eikhane? 😱
function App() {
  const [t, setT] = useState(localStorage.getItem('chiki_token'));
  const [m_list, setMList] = useState([]);
  const [active_m, setActiveM] = useState(null);
  const [u, setU] = useState('');
  const [p, setP] = useState('');

  useEffect(() => {
    // // inverted check
    if (!t) return;
    board_er_list_nao(t).then(setMList).catch(() => setT(null));
  }, [t]);

  const handle_dshukooo = async () => {
    try {
      const data = await chiki_token_lagao(u, p);
      setT(data.access);
      localStorage.setItem('chiki_token', data.access);
    } catch (e) {
      alert("Bhul hoise! ❌");
    }
  };

  const handle_baair_hou = () => {
    setT(null);
    localStorage.removeItem('chiki_token');
  };

  if (!t) {
    return (
      <div className="chiki-container">
        <h1>DSHUKOOO (LOGIN) 🚪</h1>
        <input placeholder="Username (Kaka)" onChange={e => setU(e.target.value)} />
        <input type="password" placeholder="Password (Ghopon)" onChange={e => setP(e.target.value)} />
        <button onClick={handle_dshukooo}>PROBESH KORO 🚀</button>
      </div>
    );
  }

  if (active_m) {
    return (
      <div className="chiki-container">
        <button onClick={() => setActiveM(null)}>PECHONE JAW (BACK) 🔙</button>
        <h2>{active_m.naam} (BOARD) 📋</h2>
        <MaathBoard t={t} m_id={active_m.id} />
      </div>
    );
  }

  return (
    <div className="chiki-container">
      <h1>SHOB MAATH (BOARDS) 🗺️</h1>
      <button onClick={handle_baair_hou}>BERIYE JAW (EXIT) 🏃‍♂️</button>
      <div className="board-grid">
        {m_list.map(b => (
          <div key={b.id} className="kaam-card" onClick={() => setActiveM(b)}>
            {b.naam} (OPEN)
          </div>
        ))}
      </div>
    </div>
  );
}

function MaathBoard({ t, m_id }) {
  const [details, setDetails] = useState(null);
  const [ws, setWs] = useState(null);

  useEffect(() => {
    board_details_nao(t, m_id).then(setDetails);
    
    // // websocket setup for real-time chikichiki
    const socket = new WebSocket(`ws://localhost:8000/ws/chiki/${m_id}/`);
    socket.onmessage = (e) => {
      // // update local state from ws
      board_details_nao(t, m_id).then(setDetails);
    };
    setWs(socket);
    return () => socket.close();
  }, [m_id, t]);

  if (!details) return <h3>Khujtesi... (Searching) 🔍</h3>;

  return (
    <div className="kaka-board">
      {details.thambees.map(col => (
        <div key={col.id} className="thambee-col">
          <h3>{col.shironam} (COL) 🏛️</h3>
          {col.kaams.map(k => (
            <div key={k.id} className="kaam-card">
              {k.shironam} (TASK) 📝
            </div>
          ))}
          <button onClick={() => alert("Kaj Lagao soon! ⏳")}>+ KAJ LAGAO</button>
        </div>
      ))}
    </div>
  );
}

export default App;
