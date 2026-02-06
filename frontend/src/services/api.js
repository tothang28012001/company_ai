/**
 * API Service
 * 
 * In development: Uses localhost (or proxy)
 * In production: Uses VITE_API_BASE_URL from environment variables
 */

// If the env var is set, use it. Otherwise fall back to localhost (for local dev)
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api/v1";

console.log("Connecting to API at:", API_BASE_URL); // Debugging log

export const sendMessage = async (query) => {
  try {
    // Remove trailing slash if present to avoid //chat
    const baseUrl = API_BASE_URL.replace(/\/$/, "");
    
    const response = await fetch(`${baseUrl}/chat`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ query }),
    });

    if (!response.ok) {
      throw new Error(`Server error: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error("API Call Failed:", error);
    throw error;
  }
};