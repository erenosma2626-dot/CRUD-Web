import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import { registerUser } from "../api/auth";

function Register() {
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
    if (password.length < 6) {
      setError("Sifre en az 6 karakter olmali");
      return;
    }

    try {
      await registerUser(email, password);
      navigate("/login");
    } catch (err) {
      setError(err.response?.data?.error || "Kayit basarisiz");
    }
  };

  return (
    <div className="container">
      <h2>Kayit Ol</h2>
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
        <button type="submit">Kayit Ol</button>
      </form>
      <p>
        Zaten hesabin var mi? <Link to="/login">Giris yap</Link>
      </p>
    </div>
  );
}

export default Register;