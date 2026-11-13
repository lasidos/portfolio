/// <reference types="vite/client" />

declare module '*.css';

/**
 * 빌드 대상 인물 모듈. vite.config.ts 의 alias 가 VITE_PERSON 값에 따라
 * src/persons/<id> 로 연결한다 (기본값: jihyeok).
 */
declare module '@person' {
  export const person: import('./persons/types').PersonData;
}
