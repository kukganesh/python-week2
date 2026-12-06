### Requests & Responses
* **Request:** What you send to the server to ask for an action (e.g., "give me this data" or "update this record").
* **Response:** What the server sends back to you, including a status code and the requested data or an error message.

### HTTP Methods
* **GET:** Retrieves information from the server.
* **POST:** Sends data to create new information.
* **PUT:** Updates existing information.
* **DELETE:** Deletes information.

### HTTP Status Codes
* **200:** OK (the request succeeded).
* **404:** Not Found error (the requested resource doesn't exist).
* **500:** Internal Server Error (something went wrong on the server).

### JSON
* **JSON (JavaScript Object Notation):** A lightweight text format used predominantly for structuring and transferring data between a client and a server.
* **`response.json()`:** Parses the raw JSON text from the server's response into a usable data object (like a JavaScript object or Python dictionary) in your code.
