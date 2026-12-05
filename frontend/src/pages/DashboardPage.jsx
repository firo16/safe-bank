import { useEffect } from "react";
import { useState } from "react";
import axios from 'axios';


function DashboardPage() {

    const [user, setUser] = useState(null);


    const handleMe = async () => {

        const response = await axios.get("http://localhost:8000/users/me",
            {
                withCredentials: true,
            }
        );

        setUser(response.data);

    }

    useEffect(() => {
        handleMe();

    }, []);

    return(
        <div>
            <h1>Dashboard</h1>
            <p>{user?.username}</p>
            <p>{user?.email}</p>
        </div>
    );

}

export default DashboardPage;