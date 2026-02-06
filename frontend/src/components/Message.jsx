import React from 'react';
import SourceList from './SourceList';

const Message = ({ role, content, sources }) => {
  const isUser = role === 'user';
  
  return (
    <div className={`message-row ${isUser ? 'user' : 'ai'}`}>
      <span className="sender-name">
        {isUser ? 'You' : 'Company AI'}
      </span>
      <div className="message-bubble">
        {content}
        {!isUser && <SourceList sources={sources} />}
      </div>
    </div>
  );
};

export default Message;