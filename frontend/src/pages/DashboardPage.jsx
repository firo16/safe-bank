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

        
        <div>



            <h1>Dashboard</h1>
            <p>Witaj {user?.username}</p>
            <p>{user?.email}</p>
            <h2>Saldo</h2>
            <p>12 500 PLN</p>
            <h3>Historia transakji</h3>
            <p>+2000 PLN - Wynagrodzenie</p>
            <p>-50 PLN - Żabka</p>
            <p>-300 PLN - Allegro</p>

            <button onClick={CreateAccount}>
                Utworz kąto
            </button>




            <h2>Moje kąta</h2>

            {accounts.map((account) => (
                <div key={account.id}>

                    <button onClick={ () => getOneAccount(account.id)}>
                        <p>
                            {account.account_number}
                        </p>

                        <p>
                            Saldo: {account.balance_cents}
                        </p>
                    </button>
                </div>
            ))}




            <h2>Wybrane Kąto</h2>

            <p>
                {currentAccount?.account_number}
            </p>

            <p>
                {currentAccount?.balance_cents}
            </p>

            <button onClick={() => navigate("/transfer",{state: {account: currentAccount}})}>
                Przelew
            </button>




            <h2>Historia transakcji</h2>

            {transactions.map((transaction) => (
                <div key={transaction.id}>
                    <p>
                        {transaction.title} - {transaction.amount_cents} PLN
                    </p>
                </div>
            ))}

        </div>
        

    );

}

export default DashboardPage;