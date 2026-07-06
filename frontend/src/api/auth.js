import apiClient from "./client";

export const registerUser = (email, password) => {
  return apiClient.post("/auth/register", { email, password });
};

export const loginUser = (email, password) => {
  return apiClient.post("/auth/login", { email, password });
};