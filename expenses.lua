-- Формат входного файла: категория;сумма. Пустые строки пропускаются.
-- Пример: Food;125.50. Суммы хранятся в копейках как целые числа.

local function parse_amount(text)
    -- Lua-шаблон разбирает сумму до преобразования в число.
    local rubles, fraction = text:match("^(%d+)[.,](%d%d?)$")
    if not rubles then
        rubles, fraction = text:match("^(%d+)$"), "00"
    end
    if not rubles or #rubles > 9 then
        return nil
    end
    local cents = tonumber(rubles) * 100 + tonumber((fraction .. "0"):sub(1, 2))
    return cents > 0 and cents or nil
end

local function summarize(lines)
    -- Таблица хранит итог по имени категории. Отсутствующий ключ возвращает nil.
    local categories, total, count = {}, 0, 0
    local number = 0
    for line in lines do
        number = number + 1
        if line:match("%S") then
            local category, amount = line:match("^%s*([^;]+);%s*(.-)%s*$")
            category = category and category:match("^%s*(.-)%s*$")
            local cents = amount and parse_amount(amount)
            if not category or category == "" or not cents then
                return nil, ("Line %d: expected category and positive amount"):format(number)
            end
            -- Проверка до сложения защищает общий итог от переполнения.
            if cents > math.maxinteger - total then
                return nil, ("Line %d: total is too large"):format(number)
            end
            categories[category] = (categories[category] or 0) + cents
            total, count = total + cents, count + 1
        end
    end
    return { categories = categories, total = total, count = count }
end

local function format_amount(cents)
    -- Целочисленное деление и остаток возвращают рубли и копейки.
    return ("%d.%02d RUB"):format(cents // 100, cents % 100)
end

local function show_summary(result)
    -- pairs обходит словарь, а массив имён нужен для стабильного порядка вывода.
    local names = {}
    for name in pairs(result.categories) do
        names[#names + 1] = name
    end
    table.sort(names)
    print("Expenses by category")
    for _, name in ipairs(names) do
        print(("%s: %s"):format(name, format_amount(result.categories[name])))
    end
    print(("Total: %s"):format(format_amount(result.total)))
    print(("Records: %d"):format(result.count))
end

local function main(path)
    local file, message = io.open(path, "r")
    if not file then
        return nil, message
    end
    -- Переменная с атрибутом close закрывает файл при выходе из функции.
    local input <close> = file
    local result, problem = summarize(input:lines())
    if not result then
        return nil, problem
    end
    show_summary(result)
    return true
end

local ok, message = main(arg[1] or "example.txt")
if not ok then
    io.stderr:write("Error: ", message, "\n")
    os.exit(1)
end
