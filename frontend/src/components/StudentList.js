import React, { useEffect, useState } from 'react';
import axios from 'axios';

function StudentList() {
  const [students, setStudents] = useState([]);

  useEffect(() => {
    axios.get('/students/')
      .then(res => setStudents(res.data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div>
      <h1>Student List</h1>
      <ul>
        {students.map(s => (
          <li key={s.id}>{s.name} - {s.subject}</li>
        ))}
      </ul>
    </div>
  );
}

export default StudentList;
