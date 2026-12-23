import { render, screen } from '@testing-library/react';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import StatsDashboard from './StatsDashboard';

const echartsMock = vi.hoisted(() => ({
  init: vi.fn(),
}));

vi.mock('echarts', () => ({
  init: echartsMock.init,
}));

describe('StatsDashboard', () => {
  const setOption = vi.fn();
  const resize = vi.fn();
  const dispose = vi.fn();

  beforeEach(() => {
    echartsMock.init.mockReset();
    setOption.mockReset();
    resize.mockReset();
    dispose.mockReset();
    echartsMock.init.mockReturnValue({ setOption, resize, dispose });
  });

  it('renders empty-data fallbacks', () => {
    render(<StatsDashboard />);

    expect(screen.getByText('暂无分类数据')).toBeInTheDocument();
    expect(screen.getByText('暂无趋势数据')).toBeInTheDocument();
  });

  it('initializes two charts with provided data and disposes them', () => {
    const { unmount } = render(
      <StatsDashboard
        categories={[{ name: '证件', value: 3 }]}
        trend={[{ date: '2026-12-20', count: 2 }]}
      />,
    );

    expect(echartsMock.init).toHaveBeenCalledTimes(2);
    expect(setOption).toHaveBeenCalledTimes(2);
    expect(setOption.mock.calls[0]?.[0]).toMatchObject({
      series: [{ data: [{ name: '证件', value: 3 }] }],
    });
    expect(setOption.mock.calls[1]?.[0]).toMatchObject({
      xAxis: { data: ['2026-12-20'] },
      series: [{ data: [2] }],
    });

    unmount();
    expect(dispose).toHaveBeenCalledTimes(2);
  });
});
