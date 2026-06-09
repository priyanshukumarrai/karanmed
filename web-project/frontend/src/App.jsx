import React, { useState, useEffect, useRef } from 'react';
import { MessageCircle, X, Send, Phone, Clock, Star, ShieldCheck, MapPin } from 'lucide-react';
import heroImg from './assets/hero.png';

const ChatWidget = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState([
    { role: 'agent', text: 'Hello! Welcome to Karan Medical Clinic. How can I help you today?' }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const scrollRef = useRef(null);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [messages]);

  const handleSend = async () => {
    if (!input.trim()) return;

    const userMsg = { role: 'user', text: input };
    setMessages(prev => [...prev, userMsg]);
    setInput('');
    setIsLoading(true);

    try {
      const res = await fetch('http://localhost:8000/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: input })
      });
      const data = await res.json();
      setMessages(prev => [...prev, { role: 'agent', text: data.response }]);
    } catch (err) {
      setMessages(prev => [...prev, { role: 'agent', text: "I'm having trouble connecting right now. Please call us at 078709 98505 for immediate assistance." }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="fixed bottom-6 right-6 z-50">
      {!isOpen && (
        <button 
          onClick={() => setIsOpen(true)}
          className="bg-primary hover:bg-secondary text-white p-4 rounded-full shadow-lg transition-all flex items-center gap-2"
        >
          <MessageCircle size={24} />
          <span className="font-medium">Chat with us</span>
        </button>
      )}

      {isOpen && (
        <div className="bg-white rounded-2xl shadow-2xl w-80 sm:w-96 overflow-hidden flex flex-col border border-gray-100">
          <div className="bg-primary p-4 text-white flex justify-between items-center">
            <div className="flex items-center gap-2">
              <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
              <span className="font-semibold">Karan Clinic Assistant</span>
            </div>
            <button onClick={() => setIsOpen(false)}><X size={20} /></button>
          </div>
          
          <div ref={scrollRef} className="h-96 overflow-y-auto p-4 space-y-4 bg-gray-50">
            {messages.map((m, i) => (
              <div key={i} className={`flex ${m.role === 'user' ? 'justify-end' : 'justify-start'}`}>
                <div className={`max-w-[80%] p-3 rounded-2xl ${
                  m.role === 'user' ? 'bg-primary text-white rounded-tr-none' : 'bg-white text-gray-800 shadow-sm rounded-tl-none'
                }`}>
                  {m.text}
                </div>
              </div>
            ))}
            {isLoading && (
              <div className="flex justify-start">
                <div className="bg-white p-3 rounded-2xl shadow-sm rounded-tl-none text-gray-400 flex gap-1">
                  <span className="animate-bounce">.</span>
                  <span className="animate-bounce delay-100">.</span>
                  <span className="animate-bounce delay-200">.</span>
                </div>
              </div>
            )}
          </div>

          <div className="p-4 border-t bg-white">
            <div className="flex gap-2">
              <input 
                type="text" 
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && handleSend()}
                placeholder="Type your message..."
                className="flex-1 border rounded-full px-4 py-2 focus:outline-none focus:ring-2 focus:ring-primary/50"
              />
              <button 
                onClick={handleSend}
                disabled={isLoading}
                className="bg-primary text-white p-2 rounded-full hover:bg-secondary disabled:opacity-50"
              >
                <Send size={20} />
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

const Feature = ({ icon: Icon, title, desc }) => (
  <div className="flex flex-col items-center text-center p-6 bg-white rounded-xl shadow-sm border border-gray-50 hover:shadow-md transition-shadow">
    <div className="bg-primary/10 p-3 rounded-full text-primary mb-4">
      <Icon size={24} />
    </div>
    <h3 className="text-xl font-bold mb-2 text-gray-800">{title}</h3>
    <p className="text-gray-600">{desc}</p>
  </div>
);

function App() {
  return (
    <div className="min-h-screen bg-white w-full">
      {/* Header */}
      <nav className="bg-white border-b sticky top-0 z-40">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-20 items-center">
            <div className="flex items-center gap-2">
              <div className="bg-primary text-white p-2 rounded-lg font-bold text-2xl">K</div>
              <span className="text-2xl font-extrabold text-gray-900 tracking-tight">KARAN MEDICAL</span>
            </div>
            <div className="hidden md:flex items-center gap-6">
              <div className="flex items-center gap-2 text-gray-600">
                <Clock size={18} className="text-primary" />
                <span className="font-medium">Open 24/7</span>
              </div>
              <a href="tel:07870998505" className="bg-primary text-white px-6 py-2 rounded-full font-semibold flex items-center gap-2 hover:bg-secondary transition-colors">
                <Phone size={18} />
                078709 98505
              </a>
            </div>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <div className="relative bg-gray-900 overflow-hidden">
        <div className="absolute inset-0 opacity-40">
          <img src={heroImg} alt="Clinic Exterior" className="w-full h-full object-cover" />
        </div>
        <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24 md:py-32 flex flex-col items-center text-center">
          <div className="inline-flex items-center gap-2 bg-secondary/90 text-white px-4 py-1 rounded-full text-sm font-bold mb-6 animate-fade-in">
            <Clock size={16} />
            AVAILABLE 24 HOURS • PATNA
          </div>
          <h1 className="text-4xl md:text-6xl font-black text-white mb-6 leading-tight max-w-4xl">
            Quality Medical Care <br /><span className="text-secondary">Anytime, Anywhere.</span>
          </h1>
          <p className="text-xl text-gray-200 mb-10 max-w-2xl leading-relaxed">
            Karan Medical Clinic is Patna's premier 24/7 healthcare facility. Trusted by thousands for emergency care, consultations, and specialized treatments.
          </p>
          <div className="flex flex-col sm:flex-row gap-4">
            <button className="bg-primary text-white px-8 py-4 rounded-full text-lg font-bold hover:bg-secondary transition-all shadow-xl hover:-translate-y-1">
              Book Appointment Now
            </button>
            <button className="bg-white/10 backdrop-blur-md text-white border border-white/30 px-8 py-4 rounded-full text-lg font-bold hover:bg-white/20 transition-all">
              Our Specialists
            </button>
          </div>
        </div>
      </div>

      {/* Stats/Badges */}
      <div className="bg-white py-12 border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-8">
            <div className="flex flex-col items-center">
              <div className="text-3xl font-black text-primary">5.0</div>
              <div className="flex text-yellow-400 my-1">
                {[...Array(5)].map((_, i) => <Star key={i} size={16} fill="currentColor" />)}
              </div>
              <div className="text-sm text-gray-500 font-medium uppercase tracking-wider">Google Rating</div>
            </div>
            <div className="flex flex-col items-center">
              <div className="text-3xl font-black text-primary">24/7</div>
              <div className="text-sm text-gray-500 font-medium uppercase tracking-wider mt-2">Emergency Service</div>
            </div>
            <div className="flex flex-col items-center">
              <div className="text-3xl font-black text-primary">15+</div>
              <div className="text-sm text-gray-500 font-medium uppercase tracking-wider mt-2">Specialists</div>
            </div>
            <div className="flex flex-col items-center">
              <div className="text-3xl font-black text-primary">10k+</div>
              <div className="text-sm text-gray-500 font-medium uppercase tracking-wider mt-2">Happy Patients</div>
            </div>
          </div>
        </div>
      </div>

      {/* Features */}
      <section className="py-20 bg-gray-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center mb-16">
          <h2 className="text-3xl md:text-4xl font-black text-gray-900 mb-4">Why Choose Karan Medical Clinic?</h2>
          <p className="text-gray-600 max-w-2xl mx-auto">Providing compassionate and expert medical care with state-of-the-art facilities in the heart of Patna.</p>
        </div>
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid md:grid-cols-3 gap-8">
          <Feature 
            icon={ShieldCheck} 
            title="Expert Specialists" 
            desc="Our team includes highly qualified doctors across cardiology, pediatrics, orthopedics, and more."
          />
          <Feature 
            icon={Clock} 
            title="Round-the-Clock Care" 
            desc="Health issues don't wait, and neither do we. Our doors and emergency labs are open 24/7."
          />
          <Feature 
            icon={Star} 
            title="Modern Facilities" 
            desc="Equipped with the latest diagnostic technology to ensure accurate and speedy recovery."
          />
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 bg-primary text-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col md:flex-row items-center justify-between gap-8">
          <div className="text-center md:text-left">
            <h2 className="text-3xl md:text-4xl font-black mb-4">Ready to Prioritize Your Health?</h2>
            <p className="text-primary-foreground/80 text-xl">Book your priority consultation in seconds with our AI assistant.</p>
          </div>
          <button className="bg-white text-primary px-10 py-5 rounded-full text-xl font-black hover:bg-gray-100 transition-all shadow-xl">
            Start Chat Now
          </button>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-900 text-gray-400 py-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid md:grid-cols-3 gap-12">
          <div>
            <div className="flex items-center gap-2 mb-6">
              <div className="bg-primary text-white p-1 rounded font-bold">K</div>
              <span className="text-xl font-bold text-white tracking-tight">KARAN MEDICAL</span>
            </div>
            <p className="leading-relaxed">Patna's leading 24/7 medical facility committed to excellence in patient care and clinical outcomes.</p>
          </div>
          <div>
            <h4 className="text-white font-bold mb-6 uppercase tracking-wider text-sm">Contact Us</h4>
            <div className="space-y-4">
              <div className="flex items-center gap-3">
                <MapPin size={18} className="text-primary" />
                <span>Patna, Bihar, India</span>
              </div>
              <div className="flex items-center gap-3">
                <Phone size={18} className="text-primary" />
                <span>078709 98505</span>
              </div>
            </div>
          </div>
          <div>
            <h4 className="text-white font-bold mb-6 uppercase tracking-wider text-sm">Hours</h4>
            <div className="space-y-2">
              <div className="flex justify-between border-b border-gray-800 pb-2">
                <span>Mon - Sun</span>
                <span className="text-white font-medium">Open 24/7</span>
              </div>
              <p className="text-xs mt-4">Emergency services and diagnostics are always available.</p>
            </div>
          </div>
        </div>
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 mt-12 pt-8 border-t border-gray-800 text-center text-sm">
          © {new Date().getFullYear()} Karan Medical Clinic. All rights reserved.
        </div>
      </footer>

      {/* Chat Widget */}
      <ChatWidget />
    </div>
  );
}

export default App;
