const API_BASE_URL = 'http://localhost:8000';

export async function fetchInteractions() {
  const response = await fetch(`${API_BASE_URL}/interactions`);
  return response.json();
}
