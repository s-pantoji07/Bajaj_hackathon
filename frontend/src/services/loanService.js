import api from "./api";

export const getMyLoans = async () => {
  const response = await api.get("/loan/me");

  return response.data;
};