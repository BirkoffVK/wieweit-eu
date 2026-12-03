// Sprint 31 (NAV-01 / G6, odluka Kresimira 24. 11. 2026): vlastite ikone – ispunjene, dvobojne (osnovna boja = currentColor,
// naglasak = žuta). Isti izgled na Androidu, iPhoneu i računalu; svijetla i tamna tema (currentColor prati temu).
// viewBox 24×24; aria-hidden – natpis uz ikonu nosi značenje.
type P = { className?: string };
const A = "var(--gelb)";

export function IconHeute({ className }: P) {
  return (
    <svg className={className} viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">
      <path fill="currentColor" d="M3 6.5A2.5 2.5 0 0 1 5.5 4h13A2.5 2.5 0 0 1 21 6.5V9a2.5 2.5 0 0 0 0 5v2.5a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 3 16.5V14a2.5 2.5 0 0 0 0-5V6.5Z" />
      <path fill={A} d="M12 7.6l1.25 2.55 2.8.4-2.03 1.98.48 2.79L12 14l-2.5 1.32.48-2.79-2.03-1.98 2.8-.4L12 7.6Z" />
    </svg>
  );
}
// Sprint 52: Lernen – otvorena knjiga sa žutim straničnikom
export function IconLernen({ className }: P) {
  return (
    <svg className={className} viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">
      <path fill="currentColor" d="M2 5.2C4.8 4 8 4 11 5.6V20c-3-1.6-6.2-1.6-9-.4V5.2Zm11 .4C16 4 19.2 4 22 5.2v14.4c-2.8-1.2-6-1.2-9 .4V5.6Z" />
      <path fill={A} d="M16 4.6h3v7l-1.5-1.2L16 11.6v-7Z" />
    </svg>
  );
}
export function IconFreunde({ className }: P) {
  return (
    <svg className={className} viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">
      <circle cx="15.5" cy="8" r="3.2" fill={A} />
      <path fill={A} d="M10.6 19c.3-3.2 2.4-5.5 4.9-5.5s4.6 2.3 4.9 5.5H10.6Z" />
      <circle cx="8.5" cy="8.5" r="3.6" fill="currentColor" />
      <path fill="currentColor" d="M2.5 20c.3-3.7 2.9-6.3 6-6.3s5.7 2.6 6 6.3h-12Z" />
    </svg>
  );
}
export function IconDuell({ className }: P) {
  return (
    <svg className={className} viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">
      <path fill="currentColor" d="M4 3h3.2l8.6 8.6-1.6 1.6L5.6 4.6 4 3Zm16 0h-3.2l-8.6 8.6 1.6 1.6 8.6-8.6L20 3Z" />
      <path fill={A} d="M6.2 13.4l1.4-1.4 4.4 4.4-1.4 1.4-1-1-2.4 2.4.7.7-1.4 1.4-3.5-3.5 1.4-1.4.7.7 2.4-2.4-1.3-1.3Zm11.6 0-1.4-1.4-4.4 4.4 1.4 1.4 1-1 2.4 2.4-.7.7 1.4 1.4 3.5-3.5-1.4-1.4-.7.7-2.4-2.4 1.3-1.3Z" />
    </svg>
  );
}
export function IconReisen({ className }: P) {
  return (
    <svg className={className} viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">
      <path fill="currentColor" d="M6 4.5A2.5 2.5 0 0 1 8.5 2h7A2.5 2.5 0 0 1 18 4.5V15a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3V4.5Zm2 1.5v4h8V6H8Z" />
      <circle cx="9" cy="14.2" r="1.3" fill={A} />
      <circle cx="15" cy="14.2" r="1.3" fill={A} />
      <path fill="currentColor" d="M8.2 18.5h2.2L8.6 22H6.4l1.8-3.5Zm5.4 0h2.2l1.8 3.5h-2.2l-1.8-3.5Z" />
    </svg>
  );
}
export function IconMehr({ className }: P) {
  return (
    <svg className={className} viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">
      <path
        fill="currentColor"
        d="M10.3 2h3.4l.5 2.6c.6.2 1.2.5 1.7.9l2.5-.9 1.7 2.9-2 1.7c.1.6.1 1.2 0 1.8l2 1.7-1.7 2.9-2.5-.9c-.5.4-1.1.7-1.7.9l-.5 2.6h-3.4l-.5-2.6c-.6-.2-1.2-.5-1.7-.9l-2.5.9-1.7-2.9 2-1.7a6 6 0 0 1 0-1.8l-2-1.7L5.6 3.6l2.5.9c.5-.4 1.1-.7 1.7-.9L10.3 2Z"
        transform="translate(0 2)"
      />
      <circle cx="12" cy="12" r="3" fill={A} />
    </svg>
  );
}
export function IconKonto({ className }: P) {
  return (
    <svg className={className} viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">
      <circle cx="12" cy="8" r="4" fill="currentColor" />
      <path fill="currentColor" d="M4 20.5c.4-4.2 3.7-7 8-7s7.6 2.8 8 7H4Z" />
      <circle cx="18" cy="5" r="2.6" fill={A} />
    </svg>
  );
}
