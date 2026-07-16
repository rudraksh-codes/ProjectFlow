import Header from "../components/Header";
import Sidebar from "../components/Sidebar";

function MainLayout({ children }){
    return(
        <div className="min-h-screen">
            <Header/>


            <div className="flex">
                <Sidebar/>
                <main className="flex-1 p-6 bg-gray-50">
                    {children}
                </main>
            </div>
        </div>
    );
}
export default MainLayout; 