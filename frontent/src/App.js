// src/components/PatientApp.js
import React, { useEffect, useState } from "react";
import axios from "axios";

const API_URL = "http://127.0.0.1:8000/api/patients/"; // ✅ lowercase "patients" to match Django URL

function PatientApp() {
  const [patients, setPatients] = useState([]);
  const [newPatient, setNewPatient] = useState({
    Name: "",
    Age: "",  
    Blood_group: "",
    City: "",
    Phone_number: "",
  });

  // READ
  useEffect(() => {
    axios.get(API_URL).then((res) => setPatients(res.data));
  }, []);

  // CREATE
  const addPatient = () => {
    axios.post(API_URL, newPatient).then((res) => {
      setPatients([...patients, res.data]);
      setNewPatient({ Name: "", Age: "", Blood_group: "", City: "", Phone_number: "" });
    });
  };

  // UPDATE
  const updatePatient = (id, updated) => {
    axios.put(`${API_URL}${id}/`, updated).then((res) => {
      setPatients(patients.map((p) => (p.id === id ? res.data : p)));
    });
  };

  // DELETE
  const delete_patient = (id) => {
    axios.delete(`${API_URL}${id}/`).then(() => {
      setPatients(patients.filter((p) => p.id !== id));
    });
  };

  return (
    <div style={{ padding: "20px" }}>
      <h1>Patients</h1>

      <input
        placeholder="Name"
        value={newPatient.Name}
        onChange={(e) => setNewPatient({ ...newPatient, Name: e.target.value })}
      />
      <input
        placeholder="Age"
        type="number"
        value={newPatient.Age}
        onChange={(e) => setNewPatient({ ...newPatient, Age: e.target.value })}
      />
      <input
        placeholder="Blood Group"
        value={newPatient.Blood_group}
        onChange={(e) => setNewPatient({ ...newPatient, Blood_group: e.target.value })}
      />
      <input
        placeholder="City"
        value={newPatient.City}
        onChange={(e) => setNewPatient({ ...newPatient, City: e.target.value })}
      />
      <input
        placeholder="Phone Number"
        type="number"
        value={newPatient.Phone_number}
        onChange={(e) => setNewPatient({ ...newPatient, Phone_number: e.target.value })}
      />
      <button onClick={addPatient}>Add Patient</button>

      <ul>
        {patients.map((patient) => (
          <li key={patient.id}>
            <b>{patient.Name}</b> | Age: {patient.Age} | Blood Group: {patient.Blood_group} | City: {patient.City} | Phone: {patient.Phone_number}
            <button
              onClick={() =>
                updatePatient(patient.id, { ...patient, City: "Updated City" })
              }
            >
              Update
            </button>
            <button onClick={() => 
              delete_patient(patient.id)}>Delete</button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default PatientApp;
