import { useState } from "react";
import Card from "../components/Card";
import TaskItem from "../components/TaskItem";

function ProjectList() {

  const [projects, setProjects] = useState([
    {
      id: 1,
      name: "Website Redesign",
      tasks: [
        {
          id: 101,
          title: "Design Homepage",
          status: "Completed",
          assignee: "Alice"
        },
        {
          id: 102,
          title: "Create Login Page",
          status: "Pending",
          assignee: "Bob"
        }
      ]
    },

    {
      id: 2,
      name: "Mobile App",
      tasks: [
        {
          id: 201,
          title: "Create Splash Screen",
          status: "Pending",
          assignee: "Charlie"
        }
      ]
    }
  ]);

  function toggleTask(projectId, taskId) {
    setProjects(prevProjects => 
        prevProjects.map(project => )
    )
  }