function DashboardPage() {


    const user = async () => {

        try {
            const user = await axios.get("http://localhost:8000")
        }
    }

    return(
        <div>
            <h1>Dashboard</h1>
        </div>
    );

}

export default DashboardPage;