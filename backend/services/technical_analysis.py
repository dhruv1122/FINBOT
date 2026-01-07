"""
Technical Analysis Service
==========================
Calculates technical indicators locally - NO API COSTS.
All calculations done using pandas/numpy.
"""

import pandas as pd
import numpy as np
from typing import Dict, Any, Optional, Tuple
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class TechnicalAnalysis:
    """Container for technical analysis results."""
    # RSI
    rsi: float
    rsi_signal: str  # "Overbought", "Oversold", "Neutral"
    
    # MACD
    macd: float
    macd_signal: float
    macd_histogram: float
    macd_trend: str  # "Bullish", "Bearish", "Neutral"
    
    # Moving Averages
    sma_20: float
    sma_50: float
    sma_200: float
    ema_9: float
    ema_21: float
    
    # Price vs MAs
    above_sma_20: bool
    above_sma_50: bool
    above_sma_200: bool
    golden_cross: bool  # 50 above 200
    death_cross: bool   # 50 below 200
    
    # Bollinger Bands
    bb_upper: float
    bb_middle: float
    bb_lower: float
    bb_width: float
    bb_position: str  # "Overbought", "Oversold", "Neutral"
    
    # Volume
    volume: int
    avg_volume_20: float
    volume_ratio: float  # Current / Average
    volume_signal: str  # "High", "Low", "Normal"
    
    # Momentum
    roc_10: float  # Rate of Change 10 days
    momentum: float
    
    # Volatility
    atr: float  # Average True Range
    volatility: float  # Standard deviation of returns
    
    # Support/Resistance
    support: float
    resistance: float
    
    # Trend
    trend: str  # "Uptrend", "Downtrend", "Sideways"
    trend_strength: str  # "Strong", "Moderate", "Weak"
    
    # Overall Score
    technical_score: int  # 0-100
    signal: str  # "Strong Buy", "Buy", "Neutral", "Sell", "Strong Sell"


class TechnicalAnalyzer:
    """
    Calculates technical indicators.
    All calculations run locally using pandas/numpy.
    """
    
    def __init__(self):
        # Default settings
        self.rsi_period = 14
        self.rsi_overbought = 70
        self.rsi_oversold = 30
        
        self.macd_fast = 12
        self.macd_slow = 26
        self.macd_signal = 9
        
        self.bb_period = 20
        self.bb_std = 2
    
    def analyze(self, df: pd.DataFrame, current_price: float = None) -> Optional[TechnicalAnalysis]:
        """
        Perform complete technical analysis.
        
        Args:
            df: DataFrame with OHLCV data (columns: Open, High, Low, Close, Volume)
            current_price: Current price (optional, uses last close if not provided)
            
        Returns:
            TechnicalAnalysis object
        """
        if df is None or df.empty or len(df) < 50:
            logger.warning("Insufficient data for technical analysis")
            return None
        
        try:
            close = df['Close']
            high = df['High']
            low = df['Low']
            volume = df['Volume']
            
            if current_price is None:
                current_price = close.iloc[-1]
            
            # Calculate all indicators
            rsi = self._calculate_rsi(close)
            macd_line, signal_line, histogram = self._calculate_macd(close)
            
            sma_20 = self._calculate_sma(close, 20)
            sma_50 = self._calculate_sma(close, 50)
            sma_200 = self._calculate_sma(close, 200) if len(close) >= 200 else sma_50
            
            ema_9 = self._calculate_ema(close, 9)
            ema_21 = self._calculate_ema(close, 21)
            
            bb_upper, bb_middle, bb_lower = self._calculate_bollinger(close)
            
            avg_volume = volume.rolling(window=20).mean().iloc[-1]
            current_volume = volume.iloc[-1]
            
            atr = self._calculate_atr(high, low, close)
            volatility = self._calculate_volatility(close)
            
            support, resistance = self._calculate_support_resistance(high, low, close)
            
            roc = self._calculate_roc(close, 10)
            momentum = close.iloc[-1] - close.iloc[-10] if len(close) >= 10 else 0
            
            # Determine signals
            rsi_signal = self._get_rsi_signal(rsi)
            macd_trend = self._get_macd_trend(macd_line, signal_line)
            bb_position = self._get_bb_position(current_price, bb_upper, bb_lower)
            volume_signal = self._get_volume_signal(current_volume, avg_volume)
            trend, trend_strength = self._get_trend(close, sma_50, sma_200)
            
            # Calculate overall score
            score, signal = self._calculate_score(
                rsi, macd_line, signal_line, 
                current_price, sma_20, sma_50, sma_200,
                bb_upper, bb_lower, current_volume, avg_volume
            )
            
            return TechnicalAnalysis(
                # RSI
                rsi=round(rsi, 2),
                rsi_signal=rsi_signal,
                
                # MACD
                macd=round(macd_line, 2),
                macd_signal=round(signal_line, 2),
                macd_histogram=round(histogram, 2),
                macd_trend=macd_trend,
                
                # Moving Averages
                sma_20=round(sma_20, 2),
                sma_50=round(sma_50, 2),
                sma_200=round(sma_200, 2),
                ema_9=round(ema_9, 2),
                ema_21=round(ema_21, 2),
                
                # Price vs MAs
                above_sma_20=current_price > sma_20,
                above_sma_50=current_price > sma_50,
                above_sma_200=current_price > sma_200,
                golden_cross=sma_50 > sma_200,
                death_cross=sma_50 < sma_200,
                
                # Bollinger Bands
                bb_upper=round(bb_upper, 2),
                bb_middle=round(bb_middle, 2),
                bb_lower=round(bb_lower, 2),
                bb_width=round((bb_upper - bb_lower) / bb_middle * 100, 2),
                bb_position=bb_position,
                
                # Volume
                volume=int(current_volume),
                avg_volume_20=round(avg_volume, 0),
                volume_ratio=round(current_volume / avg_volume, 2) if avg_volume > 0 else 0,
                volume_signal=volume_signal,
                
                # Momentum
                roc_10=round(roc, 2),
                momentum=round(momentum, 2),
                
                # Volatility
                atr=round(atr, 2),
                volatility=round(volatility, 2),
                
                # Support/Resistance
                support=round(support, 2),
                resistance=round(resistance, 2),
                
                # Trend
                trend=trend,
                trend_strength=trend_strength,
                
                # Overall
                technical_score=score,
                signal=signal,
            )
            
        except Exception as e:
            logger.error(f"Error in technical analysis: {str(e)}")
            return None
    
    # =========================================================================
    # INDICATOR CALCULATIONS
    # =========================================================================
    
    def _calculate_rsi(self, close: pd.Series, period: int = 14) -> float:
        """Calculate Relative Strength Index."""
        delta = close.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        
        return rsi.iloc[-1] if not pd.isna(rsi.iloc[-1]) else 50
    
    def _calculate_macd(
        self, 
        close: pd.Series, 
        fast: int = 12, 
        slow: int = 26, 
        signal: int = 9
    ) -> Tuple[float, float, float]:
        """Calculate MACD (Moving Average Convergence Divergence)."""
        ema_fast = close.ewm(span=fast, adjust=False).mean()
        ema_slow = close.ewm(span=slow, adjust=False).mean()
        
        macd_line = ema_fast - ema_slow
        signal_line = macd_line.ewm(span=signal, adjust=False).mean()
        histogram = macd_line - signal_line
        
        return macd_line.iloc[-1], signal_line.iloc[-1], histogram.iloc[-1]
    
    def _calculate_sma(self, close: pd.Series, period: int) -> float:
        """Calculate Simple Moving Average."""
        if len(close) < period:
            return close.mean()
        sma = close.rolling(window=period).mean()
        return sma.iloc[-1]
    
    def _calculate_ema(self, close: pd.Series, period: int) -> float:
        """Calculate Exponential Moving Average."""
        ema = close.ewm(span=period, adjust=False).mean()
        return ema.iloc[-1]
    
    def _calculate_bollinger(
        self, 
        close: pd.Series, 
        period: int = 20, 
        std_dev: int = 2
    ) -> Tuple[float, float, float]:
        """Calculate Bollinger Bands."""
        sma = close.rolling(window=period).mean()
        std = close.rolling(window=period).std()
        
        upper = sma + (std * std_dev)
        lower = sma - (std * std_dev)
        
        return upper.iloc[-1], sma.iloc[-1], lower.iloc[-1]
    
    def _calculate_atr(
        self, 
        high: pd.Series, 
        low: pd.Series, 
        close: pd.Series, 
        period: int = 14
    ) -> float:
        """Calculate Average True Range."""
        tr1 = high - low
        tr2 = abs(high - close.shift())
        tr3 = abs(low - close.shift())
        
        tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
        atr = tr.rolling(window=period).mean()
        
        return atr.iloc[-1]
    
    def _calculate_volatility(self, close: pd.Series, period: int = 20) -> float:
        """Calculate volatility (standard deviation of returns)."""
        returns = close.pct_change()
        volatility = returns.rolling(window=period).std() * np.sqrt(252)  # Annualized
        return volatility.iloc[-1] * 100  # As percentage
    
    def _calculate_roc(self, close: pd.Series, period: int = 10) -> float:
        """Calculate Rate of Change."""
        roc = ((close.iloc[-1] - close.iloc[-period]) / close.iloc[-period]) * 100
        return roc
    
    def _calculate_support_resistance(
        self, 
        high: pd.Series, 
        low: pd.Series, 
        close: pd.Series,
        lookback: int = 20
    ) -> Tuple[float, float]:
        """Calculate support and resistance levels."""
        recent_high = high.tail(lookback)
        recent_low = low.tail(lookback)
        
        resistance = recent_high.max()
        support = recent_low.min()
        
        return support, resistance
    
    # =========================================================================
    # SIGNAL INTERPRETATION
    # =========================================================================
    
    def _get_rsi_signal(self, rsi: float) -> str:
        """Interpret RSI value."""
        if rsi >= self.rsi_overbought:
            return "Overbought"
        elif rsi <= self.rsi_oversold:
            return "Oversold"
        else:
            return "Neutral"
    
    def _get_macd_trend(self, macd: float, signal: float) -> str:
        """Interpret MACD trend."""
        if macd > signal:
            return "Bullish"
        elif macd < signal:
            return "Bearish"
        else:
            return "Neutral"
    
    def _get_bb_position(self, price: float, upper: float, lower: float) -> str:
        """Interpret Bollinger Band position."""
        if price >= upper:
            return "Overbought"
        elif price <= lower:
            return "Oversold"
        else:
            return "Neutral"
    
    def _get_volume_signal(self, current: float, average: float) -> str:
        """Interpret volume signal."""
        if average == 0:
            return "Normal"
        ratio = current / average
        if ratio > 1.5:
            return "High"
        elif ratio < 0.5:
            return "Low"
        else:
            return "Normal"
    
    def _get_trend(
        self, 
        close: pd.Series, 
        sma_50: float, 
        sma_200: float
    ) -> Tuple[str, str]:
        """Determine trend direction and strength."""
        current = close.iloc[-1]
        
        # Trend direction
        if current > sma_50 > sma_200:
            trend = "Uptrend"
        elif current < sma_50 < sma_200:
            trend = "Downtrend"
        else:
            trend = "Sideways"
        
        # Trend strength
        if sma_50 > 0:
            deviation = abs(current - sma_50) / sma_50 * 100
            if deviation > 10:
                strength = "Strong"
            elif deviation > 5:
                strength = "Moderate"
            else:
                strength = "Weak"
        else:
            strength = "Weak"
        
        return trend, strength
    
    def _calculate_score(
        self,
        rsi: float,
        macd: float,
        macd_signal: float,
        price: float,
        sma_20: float,
        sma_50: float,
        sma_200: float,
        bb_upper: float,
        bb_lower: float,
        volume: float,
        avg_volume: float
    ) -> Tuple[int, str]:
        """Calculate overall technical score (0-100) and signal."""
        score = 50  # Start neutral
        
        # RSI contribution (-15 to +15)
        if rsi <= 30:
            score += 15  # Oversold = bullish
        elif rsi <= 40:
            score += 10
        elif rsi <= 60:
            score += 0
        elif rsi <= 70:
            score -= 10
        else:
            score -= 15  # Overbought = bearish
        
        # MACD contribution (-10 to +10)
        if macd > macd_signal:
            score += 10  # Bullish crossover
        else:
            score -= 10  # Bearish crossover
        
        # Moving average contribution (-15 to +15)
        if price > sma_200:
            score += 5
        else:
            score -= 5
            
        if price > sma_50:
            score += 5
        else:
            score -= 5
            
        if price > sma_20:
            score += 5
        else:
            score -= 5
        
        # Bollinger Band contribution (-10 to +10)
        if price <= bb_lower:
            score += 10  # Oversold
        elif price >= bb_upper:
            score -= 10  # Overbought
        
        # Volume confirmation (-5 to +5)
        if avg_volume > 0:
            vol_ratio = volume / avg_volume
            if vol_ratio > 1.5:
                score += 5 if macd > macd_signal else -5
        
        # Clamp score
        score = max(0, min(100, score))
        
        # Determine signal
        if score >= 70:
            signal = "Strong Buy"
        elif score >= 55:
            signal = "Buy"
        elif score >= 45:
            signal = "Neutral"
        elif score >= 30:
            signal = "Sell"
        else:
            signal = "Strong Sell"
        
        return score, signal
    
    # =========================================================================
    # CONVENIENCE METHODS
    # =========================================================================
    
    def get_summary(self, analysis: TechnicalAnalysis) -> Dict[str, Any]:
        """Get a simplified summary of the analysis."""
        return {
            "score": analysis.technical_score,
            "signal": analysis.signal,
            "trend": analysis.trend,
            "rsi": f"{analysis.rsi} ({analysis.rsi_signal})",
            "macd": analysis.macd_trend,
            "above_200_dma": analysis.above_sma_200,
            "support": analysis.support,
            "resistance": analysis.resistance,
        }
    
    def get_simple_explanation(self, analysis: TechnicalAnalysis) -> str:
        """Get a simple explanation in plain language."""
        explanations = []
        
        # RSI
        if analysis.rsi_signal == "Overbought":
            explanations.append("Stock is overbought (RSI > 70), may see correction")
        elif analysis.rsi_signal == "Oversold":
            explanations.append("Stock is oversold (RSI < 30), may bounce back")
        
        # MACD
        if analysis.macd_trend == "Bullish":
            explanations.append("MACD shows bullish momentum")
        else:
            explanations.append("MACD shows bearish momentum")
        
        # Trend
        if analysis.trend == "Uptrend":
            explanations.append(f"Stock is in {analysis.trend_strength.lower()} uptrend")
        elif analysis.trend == "Downtrend":
            explanations.append(f"Stock is in {analysis.trend_strength.lower()} downtrend")
        else:
            explanations.append("Stock is moving sideways")
        
        # Support/Resistance
        explanations.append(f"Support at ₹{analysis.support}, Resistance at ₹{analysis.resistance}")
        
        return " | ".join(explanations)
