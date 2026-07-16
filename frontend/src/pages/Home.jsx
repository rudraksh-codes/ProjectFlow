import Card from "../components/Card"

function Home(){
  const isLoggedIn = true; 

  const notifications = 3; 



  if(!isLoggedIn){
    return(
      <h2 className="text-red-500">
        Please Login
      </h2>
    );
  }


  return(
    <>
      <h2 className="text-3xl font-bold mb-6">
        Dashboard
      </h2>

      <Card>
        <h3 className="text-xl font-semibold">
          Welcome to ProjectFlow
        </h3>

        <p className="mt-2">
          Your task management dashboard
        </p>

        {/*Ternary*/}
        <p className="mt-3">
          {notifications > 0
          ? "You have new notifications."
          : "No notifications."
          }
        </p>

        {/*&&*/}
        {notifications > 0 && (
          <button className="mt-4 px-4 py-2 bg-blue-600 text-white rounded">
            View Notifications
          </button>
        )}

      </Card>
    </>
  );

}

export default Home ; 