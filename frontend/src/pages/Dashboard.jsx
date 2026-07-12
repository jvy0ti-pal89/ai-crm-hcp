import ChatPanel from '../components/ChatPanel';
import InteractionForm from '../components/InteractionForm';
import InteractionHistory from '../components/InteractionHistory';
import Navbar from '../components/Navbar';

function Dashboard() {
  return (
    <div>
      <Navbar />
      <div style={{ display: 'flex', gap: '1rem', padding: '1rem' }}>
        <div style={{ flex: 2 }}>
          <InteractionForm />
          <ChatPanel />
        </div>
        <div style={{ flex: 1 }}>
          <InteractionHistory />
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
