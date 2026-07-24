import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import api from "../api/axios";
import "./Login.css";

function Register() {
  const navigate = useNavigate();

  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
<<<<<<< HEAD
=======
      // Step 1: create the account
>>>>>>> main
      await api.post("users/register/", {
        name,
        email,
        password,
      });

<<<<<<< HEAD
      navigate("/");
    } catch (error) {
      alert("Registration Failed");
      console.error(error);
=======
      // Step 2: auto-login with the same credentials to get token + user
      const loginResponse = await api.post("users/login/", {
        email,
        password,
      });
      const data = loginResponse.data;

      localStorage.setItem("token", data.token);
      localStorage.setItem("user", JSON.stringify(data.user));

      // Step 3: go home, already logged in
      navigate("/");
    } catch (error) {
      const backendMessage =
        error.response?.data?.message ||
        error.response?.data?.error ||
        error.response?.data?.detail;

      if (backendMessage) {
        alert(backendMessage);
      } else if (error.response?.status === 400) {
        alert("Please check your details and try again.");
      } else if (!error.response) {
        alert("Network error — please check your connection and try again.");
      } else {
        alert("Registration failed. Please try again.");
      }

      console.error("Registration error:", error.response?.data || error);
>>>>>>> main
    }
  };

  return (
    <div className="auth-page">
      <div className="auth-card">
        <p className="auth-eyebrow">Get started</p>
        <h2 className="auth-title">Create account</h2>

        <form onSubmit={handleSubmit} className="auth-form">
          <div className="auth-field">
            <label className="auth-label">Name</label>
            <input
              type="text"
              className="auth-input"
              placeholder="Enter name"
              value={name}
              onChange={(e) => setName(e.target.value)}
              required
            />
          </div>

          <div className="auth-field">
            <label className="auth-label">Email</label>
            <input
              type="email"
              className="auth-input"
              placeholder="Enter email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          </div>

          <div className="auth-field">
            <label className="auth-label">Password</label>
            <input
              type="password"
              className="auth-input"
              placeholder="Enter 4–6 digit PIN"
              value={password}
              maxLength={6}
              pattern="[0-9]{4,6}"
              onChange={(e) => {
                const value = e.target.value;
                if (/^\d{0,6}$/.test(value)) {
                  setPassword(value);
                }
              }}
              required
            />
          </div>

          <button type="submit" className="auth-submit">
            Register
          </button>
        </form>

        <p className="auth-footer">
          Already have an account? <Link to="/login">Log in</Link>
        </p>
      </div>
    </div>
  );
}

<<<<<<< HEAD
export default Register;
=======
export default Register;
>>>>>>> main
