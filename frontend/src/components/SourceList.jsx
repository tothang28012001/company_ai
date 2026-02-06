import React from 'react';

const SourceList = ({ sources }) => {
  if (!sources || sources.length === 0) return null;

  // Deduplicate sources based on filename
  const uniqueSources = [...new Set(sources.map(s => s.source))];

  return (
    <div className="source-container">
      <div className="source-title">📚 References:</div>
      {uniqueSources.map((src, index) => (
        <span key={index} className="source-item">
          {src}
        </span>
      ))}
    </div>
  );
};

export default SourceList;