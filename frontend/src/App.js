import axios from "axios";
import { useEffect, useState } from "react";
import "./App.css";

const API = "http://127.0.0.1:8001";

function App() {
  const [status, setStatus] = useState("CHECKING...");
  const [logs, setLogs] = useState("");
  const [loading, setLoading] = useState(false);

  const fetchStatus = async () => {
    try {
      const res = await axios.get(`${API}/docker/status`);
      setStatus(res.data.status);
    } catch {
      setStatus("DOWN");
    }
  };

  const startContainer = async () => {
    setLoading(true);
    await axios.post(`${API}/docker/start`);
    await fetchStatus();
    setLoading(false);
  };

  const stopContainer = async () => {
    setLoading(true);
    await axios.post(`${API}/docker/stop`);
    await fetchStatus();
    setLoading(false);
  };

  const fetchLogs = async () => {
    const res = await axios.get(`${API}/docker/logs`);
    setLogs(res.data.logs);
  };

  useEffect(() => {
    fetchStatus();
    const interval = setInterval(fetchStatus, 5000); // auto refresh
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="app">
      <header>
        <h1>🚀 Simran’s Live DevOps Playground</h1>
        <p>Real-time Docker Control via DevOps APIs</p>
        <span className={status === "RUNNING" ? "green pulse" : "red"}>
          ● {status}
        </span>
      </header>

      <div className="actions">
        <button disabled={loading} onClick={startContainer}>▶ Start</button>
        <button disabled={loading} onClick={stopContainer}>■ Stop</button>
        <button onClick={fetchLogs}>📄 View Logs</button>
      </div>

      <pre>{logs}</pre>

      <footer>© 2025 Simran Anand</footer>
    </div>
  );
}

export default App;
