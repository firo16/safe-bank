import { useState } from "react";
import axios from 'axios';
import { useNavigate } from 'react-router-dom';

function CreateUserPage () {


    const [ username, setUsername ] = useState("");
    const [ email, setEmail ] = useState("");
    const [ password, setPassword ] = useState("");

    const navigate = useNavigate()



    const CreateUser = async () => {

        try {

            const response = await axios.post("http://localhost:8000/auth/register",
                {
                   username: username,
                   email: email,
                   password: password,
                }
            );
            
            console.log(response.response?.data);
            navigate("/");


        } catch(error) {
            console.log(error);
        }

    };

    return (
        <div className = "login-container">

            <h1>CreateUSer</h1>



            <input 
            type = "text"
            placeholder="username"
            value={username}
            onChange={(event) => setUsername(event.target.value)}
            />

            <input 
            type = "text"
            placeholder="email"
            value={email}
            onChange={(event) => setEmail(event.target.value)}
            />


            <input
            type="password"
            placeholder="password"
            value={password}
            onChange={(event) => setPassword(event.target.value)}
            />

            <button onClick={CreateUser}>
                Utwórz
            </button>

        </div>
    )
};


export default CreateUserPage;