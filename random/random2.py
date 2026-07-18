"""몬테카를로 방법으로 원주율을 추정하는 예제.

이 디렉터리 이름이 ``random``이라 표준 라이브러리 ``random`` 모듈과
이름이 겹친다. 그래서 표준 라이브러리를 파일 경로에서 직접 불러와
섀도잉 문제를 피한다.
"""

import importlib.util
import os
import sys

_STDLIB_RANDOM_PATH = os.path.join(sys.base_prefix, "lib", f"python{sys.version_info.major}.{sys.version_info.minor}", "random.py")
_spec = importlib.util.spec_from_file_location("_stdlib_random", _STDLIB_RANDOM_PATH)
_stdlib_random = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_stdlib_random)


def monte_carlo_pi(num_samples, seed=None):
    """단위 사각형 안에 무작위 점을 찍어 원주율을 추정한다.

    ``seed``를 지정하면 결과를 재현할 수 있어 테스트와 데모 모두에서
    결정론적인 출력을 얻을 수 있다.
    """
    if seed is not None:
        _stdlib_random.seed(seed)

    if num_samples <= 0:
        return 0.0

    inside = 0
    for _ in range(num_samples):
        x, y = _stdlib_random.random(), _stdlib_random.random()
        if x**2 + y**2 <= 1:
            inside += 1
    return (inside / num_samples) * 4


def estimate_pi_error(num_samples, seed=42, reference=3.1415926535):
    """추정한 PI 값과 참값 사이의 절대 오차를 반환한다."""
    estimate = monte_carlo_pi(num_samples, seed=seed)
    return abs(estimate - reference)


if __name__ == "__main__":
    pi_estimate = monte_carlo_pi(10_000_000)
    print(f"PI 추정값: {pi_estimate} (오차: {abs(pi_estimate - 3.1415926535):.5f})")
