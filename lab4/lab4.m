num = 6;

x = bitget(num, 5:-1:1);
y = bitget(num + 7, 5:-1:1);
g1 = zeros(1, 31);
for i = 1:31
    g1(i) = xor(x(5), y(5));
    fb_x = xor(x(4), x(5));
    fb_y = xor(y(2), y(5));
    x = [fb_x, x(1:4)];
    y = [fb_y, y(1:4)];
end

x = bitget(num + 1, 5:-1:1);
y = bitget(num + 2, 5:-1:1);
g2 = zeros(1, 31);
for i = 1:31
    g2(i) = xor(x(5), y(5));
    fb_x = xor(x(4), x(5));
    fb_y = xor(y(2), y(5));
    x = [fb_x, x(1:4)];
    y = [fb_y, y(1:4)];
end

g1_b = 2*g1 - 1;
g2_b = 2*g2 - 1;

vc = xcorr(g1_b, g2_b, 0, 'normalized');
disp(['Vzaimnaya korrelyaciya: ', num2str(vc)]);

figure;
autocorr(g1_b, 'NumLags', 30);
title('Автокорреляционная функция последовательности Голда');
