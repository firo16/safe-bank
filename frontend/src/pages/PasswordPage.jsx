import { useState } from "react";
import axios from 'axios';
import { useNavigate } from 'react-router-dom';
import { useLocation } from 'react-router-dom';


function PasswordPage ()  {
    const [ password, setPassword ] = useState("");

    const navigate = useNavigate();
    const location = useLocation();

    const transfer = location.state?.transfer;



   const transaktion = async () => {

        if (!transfer) {
            alert("Brak danych przelewu");
            navigate("/dashboard");
            return;
        }

        try {

            const response = await axios.post(
                "http://localhost:8000/accounts/transfer",
                {
                    ...transfer,
                    password: password
                },
                {
                    withCredentials: true
                }
            );

            console.log(response.data);

            navigate("/dashboard");

        } catch(error) {

            console.error(error.response?.data || error);

            alert("Nie udało się wykonać przelewu");

        }

    };






    return (
        <div className="login-container">

            <h2>SafeBank</h2>

            <h1>wprowadz hasło</h1>

            <input 
                type="password"
                placeholder="hasło"
                value={password}
                onChange={(event) => setPassword(event.target.value)}
            />

            <button onClick={transaktion}>
                Zatwierdź
            </button>

        </div>
    )
}

export default PasswordPage;