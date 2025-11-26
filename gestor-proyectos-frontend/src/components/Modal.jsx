import React from 'react'

export default function Modal({ visible, title, children, onClose }) {
  if (!visible) return null
  return (
    <div className="modal-backdrop">
      <div className="modal">
        <div className="modal-header">
          <strong>{title}</strong>
          <button className="modal-close" onClick={onClose}>×</button>
        </div>
        <div className="modal-body">{children}</div>
      </div>
    </div>
  )
}