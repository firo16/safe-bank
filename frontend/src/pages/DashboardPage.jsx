import { useEffect } from "react";
import { useState } from "react";
import axios from 'axios';
import { useNavigate }
from "react-router-dom";


function DashboardPage() {



    const [user, setUser] = useState(null);
    const [accounts, setAccounts] = useState([]);
    const [currentAccount, setCurrentAccount] = useState(null);
    const [ transactions, setTransactions] = useState([]);

    const navigate = useNavigate();




    const handleMe = async () => {

        const response = await axios.get("http://localhost:8000/users/me",
            {
                withCredentials: true,
            }
        );

        setUser(response.data);

    }



    const getOneAccount = async (account_id) => {
        const response = await axios.get("http://localhost:8000/accounts/one",
            {
                params: {
                    account_id: account_id
                },
                withCredentials: true,
            }
        );
        
        setCurrentAccount(response.data.account)
    }



    const CreateAccount = async () => {
        
        const response = await axios.post("http://localhost:8000/auth/create-accounts",
            {},
            {
                withCredentials: true,
            }
        );

        return 'account created'
    }



    const gettransactions = async () => {

        try {

            const response = await axios.get("http://localhost:8000/transaktions",
                {
                    params: {
                        current_account_id: currentAccount?.id
                    },
                    withCredentials: true,
                }
            );

            setTransactions(response.data);

        } catch (error) {
            console.error("Error fetching transactions:", error);
        }
    }



    const getAccounts = async () => {
        const response = await axios.get(
            "http://localhost:8000/accounts",
            {
                withCredentials: true,
            }
        );

        setAccounts(response.data.accounts);

        if (response.data.accounts.length > 0) {

            getOneAccount(response.data.accounts[0].id);

        }
    }



    const wyloguj = async () => {
        await axios.post("http://localhost:8000/auth/logout",
            {},
            {
                withCredentials: true,
            }
        );
        navigate("/");
    }


    useEffect(() => {
        handleMe();
        getAccounts();

    }, []);

    useEffect(() => {

        if(currentAccount){
            gettransactions();
        }

    }, [currentAccount]);

    return(
<div className="dashboard">

    <div className="top-bar">

        <div className="left-top">

            <h1 className="logo">
                SafeBank
            </h1>

            <p className="welcome">
                Witaj {user?.username}
            </p>

        </div>

        <div className="top-buttons">

            <button onClick={CreateAccount}>
                Utworz konto
            </button>

            <button onClick={wyloguj}>
                Wyloguj
            </button>

        </div>

    </div>

    <div className="balance-section">

        <h2>Saldo</h2>

        <p className="balance">

            {currentAccount?.balance_cents} PLN

        </p>

    </div>

    <div className="history-section">

        <h2>Historia transakcji</h2>

        {transactions.map((transaction) => (

            <div
                key={transaction.id}
                className="transaction"
            >

                {transaction.title}
                {" - "}
                {transaction.amount_cents}
                PLN

            </div>

        ))}

    </div>

    <div className="selected-account">

        <h2>Wybrane Konto</h2>

        <p>
            {currentAccount?.account_number}
        </p>

        <p>
            Saldo:
            {" "}
            {currentAccount?.balance_cents}
        </p>

        <button
            onClick={() =>
                navigate(
                    "/transfer",
                    {
                        state:{
                            account: currentAccount
                        }
                    }
                )
            }
        >
            Przelew
        </button>

    </div>

    <div className="accounts-panel">

        <h2>Moje konta</h2>

        {accounts.map((account) => (

            <div
                key={account.id}
                className="account-card"
            >

                <button
                    onClick={() =>
                        getOneAccount(account.id)
                    }
                >

                    <p>
                        {account.account_number}
                    </p>

                    <p>
                        Saldo:
                        {" "}
                        {account.balance_cents}
                    </p>

                </button>

            </div>

        ))}

    </div>

</div>
);

}

export default DashboardPage;