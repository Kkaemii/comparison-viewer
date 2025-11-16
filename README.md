# ComfyUI Workflow Comparison Deployment

comparison 관련 HTML 파일과 MP4 영상들을 정리한 배포 디렉토리입니다.

## 📁 정리된 파일들

### 1. **a100_comparison** (63 MB) ⭐ Primary
- **설명**: A100 Production vs v9 Multi vs v9 Progressive Workflow 비교
- **경로**: `/home/minho/comfy/ComfyUI/comparison_deployment/a100_comparison/`
- **비디오**: 108개
- **날짜**: 2025-10-27
- **내용**:
  - A100 CURRENT: 9 steps, SINGLE [35], 56.1s avg per video
  - V9 MULTI: 15 steps, MULTI [20,35,50], 26.0s avg per video
  - V9 PROGRESSIVE: 15 steps, PROGRESSIVE [25→35→42], 26.0s avg per video
- **하위 디렉토리**:
  - `a100_current/` - 36 videos (18 jobs × 2 frames)
  - `v9_multi/` - 36 videos
  - `v9_progressive/` - 36 videos

### 2. **auto_v7** (124 MB)
- **설명**: Extreme Parameters Testing (24 combinations)
- **경로**: `/home/minho/comfy/ComfyUI/comparison_deployment/auto_v7/`
- **비디오**: 192개 (flat structure, no subdirectories)
- **날짜**: 2025-10-23
- **파라미터 조합**:
  - LoRA Strengths: 1.5, 2.0
  - VAE Timesteps: 0.3, 0.7
  - VAE Scales: 0.3, 0.7
  - Strength values: 0.75, 0.8, 0.85
- **파일명 패턴**:
  - `BASE_15STG_lora{X}_t{Y}_s{Z}_str{W}_{IMAGENUM}.mp4`
  - `CARTOON_15STG_lora{X}_t{Y}_s{Z}_str{W}_{IMAGENUM}.mp4`

### 3. **comparison1** (63 MB)
- **설명**: Detailed A100 vs v9 Workflow Comparison (Full)
- **경로**: `/home/minho/comfy/ComfyUI/comparison_deployment/comparison1/`
- **비디오**: 108개
- **날짜**: 2025-10-27
- **구조**: a100_comparison과 동일 (archived copy)

### 4. **auto_v9_combined** (32 KB)
- **설명**: v9 Combined Phase Testing
- **경로**: `/home/minho/comfy/ComfyUI/comparison_deployment/auto_v9_combined/`
- **비디오**: 0개 (HTML only)
- **날짜**: 2025-10-26
- **참고**: HTML 비교 페이지만 있고 실제 비디오 파일은 없음

---

## 🚀 사용 방법

### 1️⃣ 로컬에서 테스트

```bash
cd /home/minho/comfy/ComfyUI/comparison_deployment
./serve_local.sh
```

- 로컬 접속: http://localhost:8899
- Cloudflared 터널을 통한 접속: https://minho-comparison.moondo.ai

### 2️⃣ Cloudflared 터널 시작

**별도 터미널에서:**

```bash
cd /home/minho/comfy/ComfyUI/comparison_deployment
./start_tunnel.sh
```

**또는 직접 실행:**

```bash
cloudflared tunnel --config /home/minho/.cloudflared/config-comparison.yml run
```

- Tunnel ID: `6b506770-edd1-488e-b598-39b28131eab6`
- Hostname: `minho-comparison.moondo.ai`
- Local Service: `http://localhost:8899`

### 3️⃣ GCS 업로드 (선택사항)

```bash
cd /home/minho/comfy/ComfyUI/comparison_deployment
./upload_to_gcs.sh your-bucket-name
```

---

## 📊 통계

| 항목 | 값 |
|------|-----|
| 총 디렉토리 | 4개 |
| 총 크기 | ~250 MB |
| 총 비디오 | 408개 |
| HTML 파일 | 4개 |

---

## 🔗 파일 구조

```
comparison_deployment/
├── index.html                    # 마스터 인덱스 (모든 비교 링크)
│
├── a100_comparison/              # 63 MB
│   ├── comparison.html
│   ├── data.js
│   ├── a100_current/             # 36 videos
│   ├── v9_multi/                 # 36 videos
│   ├── v9_progressive/           # 36 videos
│   └── metadata.json
│
├── auto_v7/                      # 124 MB
│   ├── comparison.html
│   ├── comparison_selector.html
│   ├── BASE_*.mp4                # 96 videos
│   ├── CARTOON_*.mp4             # 96 videos
│   └── metadata.json
│
├── comparison1/                  # 63 MB
│   ├── comparison.html
│   ├── data.js
│   ├── a100_current/             # 36 videos
│   ├── v9_multi/                 # 36 videos
│   ├── v9_progressive/           # 36 videos
│   └── metadata.json
│
├── auto_v9_combined/             # 32 KB
│   ├── comparison.html
│   └── metadata.json
│
├── serve_local.sh                # 로컬 서버 시작 (포트 8899)
├── start_tunnel.sh               # Cloudflared 터널 시작
└── upload_to_gcs.sh              # GCS 업로드 스크립트
```

---

## 🎯 Quick Start

**한 번에 모두 시작하기:**

```bash
# 터미널 1: 로컬 서버
cd /home/minho/comfy/ComfyUI/comparison_deployment
./serve_local.sh

# 터미널 2: Cloudflared 터널
cd /home/minho/comfy/ComfyUI/comparison_deployment
./start_tunnel.sh
```

그 다음 브라우저에서:
- **로컬**: http://localhost:8899
- **외부**: https://minho-comparison.moondo.ai

---

## 📝 비디오 파일 목록

### a100_comparison (108 videos)

**디렉토리별 비디오 개수:**
- `a100_current/`: 36 videos (18 jobs × 2 frames each)
- `v9_multi/`: 36 videos (18 jobs × 2 frames each)
- `v9_progressive/`: 36 videos (18 jobs × 2 frames each)

**Job IDs (18개):**
1. 0b83eef9-62ea-4e8d-8de0-df93295bc409
2. 178f24a5-6386-4901-af59-2f5acad263cb
3. 1850cccc-fc0b-4468-829e-848db6725024
4. 35c7841b-f9de-4a2d-828d-f6c1d77d5542
5. 3dda4d1a-3271-4dc1-8b5d-afd8e59fc83a
6. 420c68e0-6016-4e0e-9755-90817ee88939
7. 49cdf57c-8b81-488e-a59e-0025f0329a4d
8. 4f30e349-231a-463a-a414-c0a49b16be9d
9. 579bed92-308c-4503-afc3-4609961ff73c
10. 60effd42-76b9-40f1-a682-5775f3c2f7dd
11. 6e2dd6a4-d9e4-4d86-b676-1f94ff50d3d8
12. 7aea7184-89e5-48d7-8f0f-916ab7b91eea
13. 7b291be2-c4cf-4792-a465-35afcc4899dd
14. a77c2ca0-9c8b-428d-b98b-a0bd087b9737
15. b9895b99-cf03-4cd7-a0c2-088c592ba90f
16. de78778b-380c-41e9-9727-a6849517aef5
17. ee4b35c4-1b4a-42ee-9881-faad323f3696
18. f96ec6ad-e0ad-4010-88ca-f490fb7facb7

각 Job ID당 2개 프레임 (00001, 00002)

### auto_v7 (192 videos)

**파일명 패턴:**
- `BASE_15STG_lora{1.5|2.0}_t{0.3|0.7}_s{0.3|0.7}_str{0.75|0.8|0.85}_{00001-00004}.mp4`
- `CARTOON_15STG_lora{1.5|2.0}_t{0.3|0.7}_s{0.3|0.7}_str{0.75|0.8|0.85}_{00001-00004}.mp4`

**총 조합:**
- 2 workflows (BASE, CARTOON)
- 2 LoRA strengths (1.5, 2.0)
- 2 VAE timesteps (0.3, 0.7)
- 2 VAE scales (0.3, 0.7)
- 3 strength values (0.75, 0.8, 0.85)
- 4 test images

**= 2 × 2 × 2 × 2 × 3 × 4 = 192 videos**

---

## 🎨 Cloudflared 설정

설정 파일 위치: `/home/minho/.cloudflared/config-comparison.yml`

```yaml
tunnel: 6b506770-edd1-488e-b598-39b28131eab6
credentials-file: /home/minho/.cloudflared/6b506770-edd1-488e-b598-39b28131eab6.json

ingress:
  - hostname: minho-comparison.moondo.ai
    service: http://localhost:8899
  - service: http_status:404
```

---

## ⚙️ GCS 업로드 가이드

### 사전 준비

1. Google Cloud SDK 설치 확인:
   ```bash
   gsutil --version
   ```

2. GCS 인증:
   ```bash
   gcloud auth login
   ```

3. 버킷 생성 (필요시):
   ```bash
   gsutil mb gs://your-bucket-name
   ```

### 업로드 실행

```bash
cd /home/minho/comfy/ComfyUI/comparison_deployment
./upload_to_gcs.sh your-bucket-name
```

업로드 후 접속 URL:
- Private: GCS Console에서 확인
- Public: `https://storage.googleapis.com/your-bucket-name/comparisons/index.html`

---

## 💡 팁

### 1. 특정 comparison만 보기

```bash
# a100_comparison만
cd /home/minho/comfy/ComfyUI/comparison_deployment/a100_comparison
python3 -m http.server 8899
# 접속: http://localhost:8899/comparison.html
```

### 2. 파일 용량 확인

```bash
cd /home/minho/comfy/ComfyUI/comparison_deployment
du -sh *
```

### 3. 비디오 파일 개수 확인

```bash
find /home/minho/comfy/ComfyUI/comparison_deployment -name "*.mp4" | wc -l
```

### 4. metadata 확인

```bash
cat /home/minho/comfy/ComfyUI/comparison_deployment/a100_comparison/metadata.json | jq
```

---

**Last Updated**: 2025-11-16
**Generated by**: comparison_organizer.py
