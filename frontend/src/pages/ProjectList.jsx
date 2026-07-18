// import { useState } from "react";
// import Card from "../components/Card";
// import TaskItem from "../components/TaskItem";

// function ProjectList() {

//   const [projects, setProjects] = useState([
//     {
//       id: 1,
//       name: "Website Redesign",
//       tasks: [
//         {
//           id: 101,
//           title: "Design Homepage",
//           status: "Completed",
//           assignee: "Alice"
//         },
//         {
//           id: 102,
//           title: "Create Login Page",
//           status: "Pending",
//           assignee: "Bob"
//         }
//       ]
//     },

//     {
//       id: 2,
//       name: "Mobile App",
//       tasks: [
//         {
//           id: 201,
//           title: "Create Splash Screen",
//           status: "Pending",
//           assignee: "Charlie"
//         }
//       ]
//     }
//   ]);

//   function toggleTask(projectId, taskId) {

//     setProjects(prevProjects =>
//       prevProjects.map(project => {

//         if (project.id !== projectId) return project;

//         return {

//           ...project,

//           tasks: project.tasks.map(task => {

//             if (task.id !== taskId) return task;

//             return {

//               ...task,

//               status:
//                 task.status === "Completed"
//                   ? "Pending"
//                   : "Completed"

//             };

//           })

//         };

//       })
//     );

//   }

//   return (
//     <div>

//       <h1 className="text-3xl font-bold mb-6">
//         Project List
//       </h1>

//       {projects.map(project => (

//         <Card key={project.id}>

//           <h2 className="text-xl font-semibold mb-4">

//             {project.name}

//           </h2>

//           <p className="mb-4">

//             Total Tasks : {project.tasks.length}

//           </p>

//           {project.tasks.map(task => (

//             <TaskItem
//               key={task.id}
//               id={task.id}
//               title={task.title}
//               status={task.status}
//               assignee={task.assignee}
//               onToggle={() =>
//                 toggleTask(project.id, task.id)
//               }
//             />

//           ))}

//         </Card>

//       ))}

//     </div>
//   );

// }

// export default ProjectList;