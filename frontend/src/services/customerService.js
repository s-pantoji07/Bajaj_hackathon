import api from "./api";

export const getCurrentCustomer = async () => {
  const response = await api.get("/customer/me");

  return response.data;
};