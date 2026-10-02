export function debounce(fn, delay) {
    let timer;

    return function (searchText) {
        clearTimeout(timer);

        timer = setTimeout(() => {
            fn(searchText);
        }, delay);
    };
}