import React, { useContext } from 'react';
import { Link } from 'react-router-dom';
import { ThemeContext } from '../context/ThemeContext';
import { FiSun, FiMoon, FiHome } from 'react-icons/fi';

const AuthLayout = ({ title = 'DiningIn AI', subtitle, children }) => {
  const { theme, toggleTheme } = useContext(ThemeContext);

  return (
    <div style={{ display: 'flex', minHeight: '100vh', justifyContent: 'center', alignItems: 'center', position: 'relative', overflow: 'hidden', padding: '100px 16px 16px 16px', background: 'var(--bg-app)' }}>
      {/* Background blobs for premium depth */}
      <div style={{ position: 'absolute', width: '300px', height: '300px', background: 'var(--primary-glow)', borderRadius: '50%', filter: 'blur(80px)', top: '-50px', left: '-50px', zIndex: 0 }}></div>
      <div style={{ position: 'absolute', width: '300px', height: '300px', background: 'var(--primary-glow)', borderRadius: '50%', filter: 'blur(80px)', bottom: '-50px', right: '-50px', zIndex: 0 }}></div>

      {/* Navigation Header */}
      <header className="glass" style={{ position: 'absolute', top: 0, left: 0, right: 0, zIndex: 10, padding: '16px 0', borderBottom: '1px solid var(--border-color)', background: 'var(--bg-surface-glass)' }}>
        <div className="container" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <Link to="/" style={{ fontSize: '1.4rem', fontWeight: '800', fontFamily: 'var(--font-display)', textDecoration: 'none' }} className="text-gradient">
            DiningIn AI
          </Link>
          <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
            <Link to="/" className="btn btn-secondary" style={{ padding: '8px 16px', fontSize: '0.85rem', display: 'flex', alignItems: 'center', gap: '6px' }}>
              <FiHome /> Back to Home
            </Link>
            <button onClick={toggleTheme} className="btn btn-secondary" style={{ padding: '8px', borderRadius: '50%' }} aria-label="Toggle theme">
              {theme === 'light' ? <FiMoon size={16} /> : <FiSun size={16} />}
            </button>
          </div>
        </div>
      </header>

      <div className="glass animate-fade" style={{ width: '100%', maxWidth: '420px', padding: '40px', borderRadius: 'var(--radius-lg)', boxShadow: 'var(--shadow-lg)', zIndex: 1 }}>
        <div style={{ textAlign: 'center', marginBottom: '32px' }}>
          <h2 className="text-gradient" style={{ fontFamily: 'var(--font-display)', fontSize: '2.2rem', fontWeight: 'bold', marginBottom: '8px' }}>{title}</h2>
          {subtitle && <p style={{ color: 'var(--text-muted)' }}>{subtitle}</p>}
        </div>
        {children}
      </div>
    </div>
  );
};

export default AuthLayout;
