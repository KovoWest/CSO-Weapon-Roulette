"""현재 실행 중인 로컬 1인 운영 세션.

이 프로젝트는 서버, 소켓, 계정 동기화 없이 실행되는 단독 데스크톱 앱이다.
이 클래스를 별도로 둔 이유는 향후 설정·잠금·세션 만료를 추가하더라도
네트워크 기능을 도입하지 않고도 운영 정책을 확장하기 위해서다.

수정 영향: private_mode 정책을 바꾸면 결과 노출 방식과 안내 문구가 달라진다.
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class LocalSession:
    """한 번 실행된 앱 인스턴스의 단독 운영 상태."""

    started_at: str
    private_mode: bool = True
    network_enabled: bool = False

    @classmethod
    def create(cls) -> "LocalSession":
        """현재 실행 시각으로 로컬 전용 세션을 만든다."""
        return cls(datetime.now().isoformat(timespec="seconds"))

    @property
    def banner_text(self) -> str:
        """사용자에게 현재 결과가 이 앱 화면에만 표시됨을 알린다."""
        return "LOCAL ONLY  ·  PRIVATE OPERATOR MODE  ·  결과는 현재 사용자 화면에만 표시됩니다"

