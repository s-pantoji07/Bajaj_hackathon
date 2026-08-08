import api from "./api";

export const loginUser = async (email, password) => {
  const response = await api.post("/auth/login", {
    email,
    password,
  });

  return response.data;
};

export const registerUser = async (
  name,
  email,
  password,
  customer_id
) => {
  const response = await api.post("/auth/register", {
    name,
    email,
    password,
    customer_id,
  });

  return response.data;
};

export const logoutUser = () => {
  localStorage.removeItem("access_token");
  localStorage.removeItem("user");
};