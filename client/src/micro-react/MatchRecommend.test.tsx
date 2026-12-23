import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import MatchRecommend from './MatchRecommend';

describe('MatchRecommend', () => {
  it('renders an empty-state fallback', () => {
    render(<MatchRecommend />);
    expect(screen.getByText('暂无疑似匹配')).toBeInTheDocument();
  });

  it('renders matching item details', () => {
    render(
      <MatchRecommend
        matches={[
          {
            id: 1,
            title: '拾到学生证',
            category_name: '证件',
            location: '图书馆',
            description: '蓝色卡套',
          },
        ]}
      />,
    );

    expect(screen.getByText('拾到学生证')).toBeInTheDocument();
    expect(screen.getByText(/证件/)).toBeInTheDocument();
    expect(screen.getByText(/图书馆/)).toBeInTheDocument();
    expect(screen.getByText('蓝色卡套')).toBeInTheDocument();
  });
});
