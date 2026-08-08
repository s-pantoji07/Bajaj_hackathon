import { createContext, useContext, useEffect, useState } from "react";

import {
  loginUser,
  logoutUser,
} from "../services/authService";

import { getCurrentCustomer } from "../services/customerService";
import { getMyLoans } from "../services/loanService";

const AuthContext = createContext(null);

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [customer, setCustomer] = useState(null);
  const [loans, setLoans] = useState([]);

  const [loading, setLoading] = useState(true);

  // --------------------------------------------------
  // Restore session
  // --------------------------------------------------

  useEffect(() => {
    const restoreSession = async () => {
      const token = localStorage.getItem("access_token");
      const storedUser = localStorage.getItem("user");

      if (!token || !storedUser) {
        setLoading(false);
        return;
      }

      try {
        const parsedUser = JSON.parse(storedUser);

        setUser(parsedUser);

        const [customerData, loanData] = await Promise.all([
          getCurrentCustomer(),
          getMyLoans(),
        ]);

        setCustomer(customerData);
        setLoans(loanData.loans || []);
      } catch (error) {
        console.error("Failed to restore session", error);

        localStorage.removeItem("access_token");
        localStorage.removeItem("user");

        setUser(null);
      } finally {
        setLoading(false);
      }
    };

    restoreSession();
  }, []);

  // --------------------------------------------------
  // Login
  // --------------------------------------------------

  const login = async (email, password) => {
    const data = await loginUser(email, password);

    localStorage.setItem(
      "access_token",
      data.access_token
    );

    localStorage.setItem(
      "user",
      JSON.stringify(data.user)
    );

    setUser(data.user);

    // Fetch personalized customer information
    const [customerData, loanData] = await Promise.all([
      getCurrentCustomer(),
      getMyLoans(),
    ]);

    setCustomer(customerData);
    setLoans(loanData.loans || []);

    return data;
  };

  // --------------------------------------------------
  // Logout
  // --------------------------------------------------

  const logout = () => {
    logoutUser();

    setUser(null);
    setCustomer(null);
    setLoans([]);
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        customer,
        loans,
        loading,
        isAuthenticated: !!user,
        login,
        logout,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => {
  return useContext(AuthContext);
};