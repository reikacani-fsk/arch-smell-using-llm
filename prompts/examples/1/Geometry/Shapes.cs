namespace Geometry.Shapes;

public interface IShape
{
    double Area { get; }
}

public abstract class RegularPolygon(int sides, double side) : IShape
{
    public double Area => sides * side * side / (4 * Math.Tan(Math.PI / sides));
}

public class Triangle(double side) : RegularPolygon(3, side);
public class Square(double side) : RegularPolygon(4, side);
public class Pentagon(double side) : RegularPolygon(5, side);
public class Hexagon(double side) : RegularPolygon(6, side);
public class Heptagon(double side) : RegularPolygon(7, side);
public class Octagon(double side) : RegularPolygon(8, side);
public class Nonagon(double side) : RegularPolygon(9, side);
public class Decagon(double side) : RegularPolygon(10, side);
public class Hendecagon(double side) : RegularPolygon(11, side);
public class Dodecagon(double side) : RegularPolygon(12, side);
public class Tridecagon(double side) : RegularPolygon(13, side);
public class Tetradecagon(double side) : RegularPolygon(14, side);
public class Pentadecagon(double side) : RegularPolygon(15, side);
public class Hexadecagon(double side) : RegularPolygon(16, side);
public class Heptadecagon(double side) : RegularPolygon(17, side);
public class Octadecagon(double side) : RegularPolygon(18, side);
public class Enneadecagon(double side) : RegularPolygon(19, side);
public class Icosagon(double side) : RegularPolygon(20, side);

public class Circle(double radius) : IShape { public double Area => Math.PI * radius * radius; }
public class Semicircle(double radius) : IShape { public double Area => Math.PI * radius * radius / 2; }
public class Sector(double radius, double angle) : IShape { public double Area => angle / 2 * radius * radius; }
public class Annulus(double outer, double inner) : IShape { public double Area => Math.PI * (outer * outer - inner * inner); }
public class Ellipse(double a, double b) : IShape { public double Area => Math.PI * a * b; }
public class Rectangle(double width, double height) : IShape { public double Area => width * height; }
public class Parallelogram(double length, double height) : IShape { public double Area => length * height; }
public class Rhombus(double d1, double d2) : IShape { public double Area => d1 * d2 / 2; }
public class Kite(double d1, double d2) : IShape { public double Area => d1 * d2 / 2; }
public class Trapezoid(double a, double b, double height) : IShape { public double Area => (a + b) / 2 * height; }
public class RightTriangle(double a, double b) : IShape { public double Area => a * b / 2; }
public class IsoscelesTriangle(double length, double height) : IShape { public double Area => length * height / 2; }
