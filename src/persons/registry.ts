import type { PersonData } from './types';
import { person as jihyeok } from './jihyeok';
import { person as person2 } from './person2';

/**
 * 등록된 인물 목록.
 *
 * 앱 번들은 이 파일을 import 하지 않는다 — 실제 화면은 vite alias `@person`이
 * 가리키는 인물 모듈 하나만 번들에 포함한다(다른 인물 정보가 섞이지 않도록).
 * 이 레지스트리는 (1) vite.config가 빌드 대상 인물의 메타를 읽을 때,
 * (2) tsc가 모든 인물 데이터를 타입 검사할 때 쓰인다.
 */
export const persons = { jihyeok, person2 } satisfies Record<string, PersonData>;

export type PersonId = keyof typeof persons;

export const DEFAULT_PERSON: PersonId = 'jihyeok';

export function isPersonId(id: string | undefined): id is PersonId {
  return !!id && Object.prototype.hasOwnProperty.call(persons, id);
}

export function resolvePerson(id?: string): PersonData {
  return isPersonId(id) ? persons[id] : persons[DEFAULT_PERSON];
}
