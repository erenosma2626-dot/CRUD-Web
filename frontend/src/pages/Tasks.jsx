import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import apiClient from "../api/client";

function Tasks() {
  const [tasks, setTasks] = useState([]);
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [dbChoice, setDbChoice] = useState("mssql");
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const token = localStorage.getItem("token");

  const fetchTasks = async () => {
    try {
      const response = await apiClient.get(`/tasks/?db_choice=${dbChoice}`, {
        headers: { Authorization: `Bearer ${token}` },
      });
      setTasks(response.data);
    } catch (err) {
      setError("Gorevler yuklenemedi");
    }
  };

  useEffect(() => {
    if (!token) {
      navigate("/login");
      return;
    }
    fetchTasks();
  }, [dbChoice]);

  const handleAddTask = async (e) => {
    e.preventDefault();
    if (!title) {
      setError("Baslik bos birakilamaz");
      return;
    }
    try {
      await apiClient.post(
        `/tasks/?db_choice=${dbChoice}`,
        { title, description },
        { headers: { Authorization: `Bearer ${token}` } }
      );
      setTitle("");
      setDescription("");
      fetchTasks();
    } catch (err) {
      setError("Gorev eklenemedi");
    }
  };

  const handleDeleteTask = async (taskId) => {
    try {
      await apiClient.delete(`/tasks/${taskId}?db_choice=${dbChoice}`, {
        headers: { Authorization: `Bearer ${token}` },
      });
      fetchTasks();
    } catch (err) {
      setError("Gorev silinemedi");
    }
  };

  const handleLogout = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };

  return (
    <div className="container">
      <div className="page-header">
      <h2>Gorevler</h2>
    <button className="logout-btn" onClick={handleLogout}>Cikis Yap</button>
  </div>

      <select
        className="db-select"
        value={dbChoice}
        onChange={(e) => setDbChoice(e.target.value)}
      >
        <option value="mssql">MSSQL</option>
        <option value="mongo">MongoDB</option>
      </select>

      <form onSubmit={handleAddTask}>
        <input
          type="text"
          placeholder="Baslik"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
        />
        <input
          type="text"
          placeholder="Aciklama"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        />
        <button type="submit">Ekle</button>
      </form>

      {error && <p className="error-text">{error}</p>}

      <ul className="task-list">
        {tasks.map((task) => (
          <li key={task.id} className="task-item">
            <div>
              <strong>{task.title}</strong> — {task.description}
            </div>
            <button onClick={() => handleDeleteTask(task.id)}>Sil</button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default Tasks;