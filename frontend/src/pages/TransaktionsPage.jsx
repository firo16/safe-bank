import { useState } from "react";
import axios from 'axios';
import { useNavigate } from 'react-router-dom';
import { useLocation } from 'react-router-dom';

function TransaktionPage ()  {

    const [ target_ac, setTarget_ac ] = useState('')
    const [ client_ac, setClient_ac ] = useState('')
    const [ amount, setAmount ] = useState("")
    const [ title, setTitle ] = useState("")


    const navigate = useNavigate();
    const location = useLocation();

    const currentAccount = location.state.account;

    const transaktion = async () => {
        try{

            const response = await axios.post("http://localhost:8000/accounts/transfer",
                {
                    target_account_number: target_ac,
                    client_account_number: currentAccount.account_number,
                    transaktion_amount: amount,
                    transaktion_title: title,
                },
                {
                    withCredentials: true,
                }
            );

            console.log(response.data)

            navigate("/dashboard");

        } catch(error) {
            console.error(error);
        }

    };


    return (
        <div className="transfer-page">

            <h1>SafeBank</h1>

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
            type = "number"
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