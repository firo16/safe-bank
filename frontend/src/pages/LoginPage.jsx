import { useState } from "react";
import axios from 'axios';
import { useNavigate } from 'react-router-dom';




function LoginPage() {

  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const navigate = useNavigate()

  const handleLogin = async () => {

    try {

      const response = await axios.post(
        "http://localhost:8000/auth/login",
        {
          username: username,
          password: password,
        },
        {
          withCredentials: true,
        }
      );

      console.log(response.data);

       navigate("/dashboard");

    } catch(error) {

      console.log(error);

    }

  };




  return (
    <div className="login-container">

      

      <h1>SafeBank</h1>

      <input
        type="text"
        placeholder="Login"
        value={username}
        onChange={(event) => setUsername(event.target.value)

        }
      />

      <input
        type="password"
        placeholder="Hasło"
        value={password}
        onChange={(event) => setPassword(event.target.value)

        }
      />

      <br />

      <button onClick={handleLogin}>
        Zaloguj
      </button>

      <button onClick={() => navigate("/CreateUser")}>
        Create User
      </button>


    </div>

      
  );
}

export default LoginPage;