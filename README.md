# 유지혁 포트폴리오

풀스택 개발자 유지혁의 포트폴리오 사이트입니다.

- **기술 스택**: React 18, TypeScript, Vite
- **참고**: [ssongmi.github.io](https://ssongmi.github.io/) 스타일 반영

## PDF 파일

플로팅 버튼에서 사용하는 파일:

- **이력서 다운로드**: `public/이력서_20260214.pdf` (직접 추가)
- **포트폴리오 PDF**: `public/portfolio.pdf` — `src/data.ts` 기준으로 자동 생성

포트폴리오 PDF 재생성:

```bash
npm run generate-pdf
```

## 로컬 실행

```bash
npm install
npm run dev
```

브라우저에서 http://localhost:5173 으로 접속합니다.

## 빌드

```bash
npm run build
```

`dist` 폴더에 정적 파일이 생성됩니다.

## GitHub Pages 배포

### 사전 조건

- **Git 저장소 + GitHub 원격 필수**: `npm run deploy`는 `git remote origin`이 있어야 동작합니다.
- GitHub에 빈 저장소를 만든 뒤:
  ```bash
  git init
  git add .
  git commit -m "Initial commit"
  git remote add origin https://github.com/YOUR_USERNAME/portfolio.git
  git branch -M main
  git push -u origin main
  ```
- 원격 없이 한 번만 배포하려면:  
  `npx gh-pages -d dist -r https://github.com/YOUR_USERNAME/portfolio.git`  
  (YOUR_USERNAME을 본인 GitHub 사용자명으로 바꾸세요.)

### 방법 1: gh-pages 패키지 (수동 배포)

1. 저장소 설정에서 **Settings → Pages** 에서 Source를 **Deploy from a branch** 로 두고, Branch는 **gh-pages** / **(root)** 로 설정합니다(스크립트가 `gh-pages` 브랜치에 푸시합니다).

2. **Repository name**이 `portfolio`인 경우  
   `vite.config.ts`의 `base: '/portfolio/'` 를 유지합니다.

3. **Repository name**이 `{username}.github.io` 인 경우(사용자/조직 페이지)  
   `vite.config.ts`에서 `base: '/'` 로 변경한 뒤 빌드합니다.

4. 배포 실행:

```bash
npm run deploy
```

최초 1회 GitHub 인증이 필요할 수 있습니다. 배포 후 주소는 다음과 같습니다.

- `https://{username}.github.io/portfolio/` (repo 이름이 portfolio일 때)
- `https://{username}.github.io/` (repo 이름이 {username}.github.io일 때)

### 방법 2: GitHub Actions (자동 배포)

`main` 브랜치에 푸시할 때마다 자동으로 GitHub Pages에 배포하려면 `.github/workflows/deploy.yml` 이 포함되어 있습니다.  
저장소 **Settings → Pages** 에서 Source를 **GitHub Actions** 로 선택하면 됩니다.

## 프로젝트 구조

```
src/
  persons/
    types.ts        # 인물 데이터 스키마
    registry.ts     # 등록된 인물 목록 (vite.config / 타입검사용)
    jihyeok/        # 유지혁 포트폴리오 데이터
    person2/        # 두 번째 인물 데이터
  components/
    TossPage.tsx    # 실제 화면 (인물 데이터만 읽어서 렌더)
  App.tsx
  main.tsx
  index.css
```

화면(UI)은 모든 인물이 공유하고, **바뀌는 것은 `src/persons/<id>/index.ts` 내용뿐**입니다.

## 인물 전환 (여러 사람의 포트폴리오)

빌드 대상 인물은 `VITE_PERSON` 환경변수로 고릅니다(기본값 `jihyeok`).

```bash
npm run dev                         # 기본 인물
VITE_PERSON=person2 npm run dev     # 두 번째 인물
VITE_PERSON=person2 npm run build   # 두 번째 인물 빌드
```

- 번들에는 **선택된 인물의 데이터만** 포함됩니다(다른 인물 정보가 섞이지 않음).
- `<title>`·OG·JSON-LD 등 SEO 메타는 `src/persons/<id>/index.ts` 의 `meta.seo` 값으로 빌드 시 주입됩니다(`vite.config.ts` 의 `personSeo` 플러그인).
- 배포 경로(`base`)도 인물 데이터의 `meta.basePath` 를 따릅니다. 저장소 이름이 `{username}.github.io` 라면 `basePath: '/'` 로 두세요.
- PDF는 `public/` 에 두고 `meta.files` 에 파일명을 적습니다. 비워 두면 해당 다운로드 버튼이 표시되지 않습니다.

### 새 인물 추가

1. `src/persons/<id>/index.ts` 생성 (`person2` 를 복사해 내용 교체)
2. `src/persons/registry.ts` 의 `persons` 에 등록
3. `VITE_PERSON=<id> npm run build`

인물별로 각자의 GitHub Pages에 올리려면 저장소를 따로 두거나, Actions 워크플로에서 `VITE_PERSON` 을 지정해 각각 배포하세요.
