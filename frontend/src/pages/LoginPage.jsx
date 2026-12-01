import { useState } from "react"

const [username, setUsername] = useState("");
const [password, setPassword] = useState("");


async function login() {

    await fetch("http://127.0.0.1:8000/auth/login",
        {
            method: "POST",
            credentials: "include",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                username: username,
                password: password
            })
        }
    )


}