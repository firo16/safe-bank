import LoginPage from "./pages/LoginPage";
import DashboardPage from "./pages/DashboardPage";
import { Routes, Route } from "react-router-dom";
import TransaktionPage from "./pages/TransaktionsPage";
import CreateUSerPage from "./pages/CreateUserPge"


function App() {

  return (

    <Routes>

      <Route
        path="/"
        element={<LoginPage />}
      />

      <Route 
        path="/dashboard"
        element={<DashboardPage />}
      />

      <Route
        path="/transfer"
        element={<TransaktionPage />}
      />

      <Route
       path="/CreateUser"
       element={<CreateUSerPage />}
      />

    </Routes>

  


  );

}

export default App;