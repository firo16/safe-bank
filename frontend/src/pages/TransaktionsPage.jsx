import { useState } from "react";
import axios from 'axios';
import { useNavigate } from 'react-router-dom';

function TransaktionPage ()  {

    const [ target_ac, setTarget_ac ] = useState('')
    const [ client_ac, setClient_ac ] = useState('')
    const [ amount, setAmount ] = useState("")
    const [ title, setTitle ] = useState("")

    const transaktion = async () => {
        try{

            const response = await axios.post("http://localhost:8000/accounts/transfer",
                {
                    target_account_number: target_account_number,
                    client_account_number: client_account_number,
                    transaktion_amount: transaktion_amount,
                    transaktion_title: transaktion_title,
                },
                {
                    withCredentials: true,
                }
            );

            console.log(response.data)

            Navigate("/dashboard");

        } catch(error) {

        }

    };


    return (
        <div>
            <h1>Przelew</h1>

            <p>kato docelowe</p>

            <input 
            type = "text"
            placeholder = "do kogo"
            value = {target_ac}
            onChange={(event) => setTarget_ac(event.target.value)}
            />

            <p>Illosc</p>

            <input 
            type = "integer"
            placeholder = "amount"
            value = {amount}
            onChange={(event) => setAmount(event.target.value)}
            />

            <p>Tytuł</p>

            <input
            type="text"
            placeholder = "Title"
            value = {title}
            onChange={(event) => setTitle(event.target.value)}
            />


            <button onClick={transaktion}>
                Przelac
            </button>

        </div>
    );
}

export default TransaktionPage;