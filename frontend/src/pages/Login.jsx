import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import { loginUser } from "../api/auth";

function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");

    if (!email || !password) {
      setError("Email ve sifre bos birakilamaz");
      return;
    }

    try {
      const response = await loginUser(email, password);
      localStorage.setItem("token", response.data.access_token);
      navigate("/tasks");
    } catch (err) {
      setError(err.response?.data?.error || "Giris basarisiz");
    }
  };

  return (
    <div className="container">
      <h2>Giris Yap</h2>
      <form onSubmit={handleSubmit}>
        <input
          type="email"
          placeholder="Email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />
        <input
          type="password"
          placeholder="Sifre"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />
        {error && <p className="error-text">{error}</p>}
        <button type="submit">Giris Yap</button>
      </form>
      <p>
        Hesabin yok mu? <Link to="/register">Kayit ol</Link>
      </p>
    </div>
  );
}

export default Login;