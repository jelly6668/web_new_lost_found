import { useEffect, useRef } from 'react';
import * as echarts from 'echarts';

export interface CategoryDatum {
  name: string;
  value: number;
}

export interface TrendDatum {
  date: string;
  count: number;
}

export interface StatsDashboardProps {
  categories?: readonly CategoryDatum[];
  trend?: readonly TrendDatum[];
}

export default function StatsDashboard({
  categories = [],
  trend = [],
}: StatsDashboardProps): JSX.Element {
  const pieRef = useRef<HTMLDivElement>(null);
  const trendRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const pieElement = pieRef.current;
    const trendElement = trendRef.current;
    if (!pieElement || !trendElement) return;

    const pieChart = echarts.init(pieElement);
    const trendChart = echarts.init(trendElement);

    pieChart.setOption({
      tooltip: { trigger: 'item' },
      series: [
        {
          name: '分类',
          type: 'pie',
          radius: ['35%', '70%'],
          data: categories.map(({ name, value }) => ({ name, value })),
        },
      ],
    });

    trendChart.setOption({
      tooltip: { trigger: 'axis' },
      xAxis: {
        type: 'category',
        data: trend.map(({ date }) => date),
      },
      yAxis: { type: 'value', minInterval: 1 },
      series: [
        {
          name: '新增物品',
          type: 'line',
          smooth: true,
          data: trend.map(({ count }) => count),
        },
      ],
    });

    const resize = (): void => {
      pieChart.resize();
      trendChart.resize();
    };
    window.addEventListener('resize', resize);

    return () => {
      window.removeEventListener('resize', resize);
      pieChart.dispose();
      trendChart.dispose();
    };
  }, [categories, trend]);

  return (
    <section className="stats-dashboard" aria-label="数据统计">
      <h2>数据统计</h2>
      <div className="stats-grid">
        <article>
          <h3>分类占比</h3>
          <div ref={pieRef} className="chart" />
          {categories.length === 0 && <p className="empty">暂无分类数据</p>}
        </article>
        <article>
          <h3>近 7 天趋势</h3>
          <div ref={trendRef} className="chart" />
          {trend.length === 0 && <p className="empty">暂无趋势数据</p>}
        </article>
      </div>
      <style>{`
        .stats-dashboard { margin-top: 24px; padding: 20px; background: #fff; border-radius: 8px; }
        .stats-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; }
        .stats-grid article { position: relative; min-width: 0; }
        .chart { width: 100%; height: 280px; }
        .empty { position: absolute; inset: 50% 0 auto; text-align: center; color: #909399; }
        @media (max-width: 700px) { .stats-grid { grid-template-columns: 1fr; } }
      `}</style>
    </section>
  );
}
